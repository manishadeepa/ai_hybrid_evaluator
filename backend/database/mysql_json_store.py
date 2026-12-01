"""MySQL persistence adapter that preserves the JSON repository interface."""

from copy import deepcopy
import hashlib
import json
import threading
import time
from pathlib import Path

from sqlalchemy import Column, DateTime, JSON, MetaData, String, Table, func, insert, select, update
from sqlalchemy.dialects.mysql import insert as mysql_insert
from sqlalchemy.engine import Engine, URL
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy import create_engine, text

from backend.database.mysql_unit_of_work import document_connection, in_write_unit_of_work
from backend.data_paths import CONFIG_DIR


CONFIGURATION_FILE = CONFIG_DIR / "database_configurations.json"
_ENGINE_LOCK = threading.RLock()
_ENGINES: dict[str, Engine] = {}
_SCHEMA_READY: set[str] = set()
_STORE_CACHE_LOCK = threading.RLock()
_STORE_CACHE: dict[str, object] = {"key": None, "store": None}
_METADATA = MetaData()
_DOCUMENTS = Table(
    "application_json_documents",
    _METADATA,
    Column("document_id", String(64), primary_key=True),
    Column("document_key", String(1024), nullable=False),
    Column("payload", JSON, nullable=False),
    Column(
        "updated_at",
        DateTime(timezone=True),
        nullable=False,
        server_default=func.current_timestamp(),
        onupdate=func.current_timestamp(),
    ),
    mysql_engine="InnoDB",
)


def _active_mysql_configuration() -> dict | None:
    if not CONFIGURATION_FILE.exists():
        return None
    try:
        rows = json.loads(CONFIGURATION_FILE.read_text(encoding="utf-8-sig"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise ValueError("Database configuration cannot be read.") from exc
    if not isinstance(rows, list) or any(not isinstance(row, dict) for row in rows):
        raise ValueError("Database configuration is invalid.")

    profile = next(
        (
            row for row in rows
            if row.get("profile_type") == "mysql" and row.get("active") is True
        ),
        None,
    )
    if profile is None:
        return None

    configuration = profile.get("configuration")
    credentials = profile.get("credentials")
    if not isinstance(configuration, dict):
        raise ValueError("The active MySQL configuration is incomplete.")
    if not isinstance(credentials, dict):
        if profile.get("credentials_encrypted"):
            raise ValueError(
                "The active MySQL credentials use legacy encryption and must be re-saved "
                "using scripts/activate_mysql.py or Admin Settings."
            )
        raise ValueError("The active MySQL configuration is incomplete.")

    required = ("host", "port", "database", "ssl_mode")
    if any(not configuration.get(key) for key in required):
        raise ValueError("The active MySQL configuration is incomplete.")
    if not credentials.get("username") or not credentials.get("password"):
        raise ValueError("The active MySQL credentials are incomplete.")
    return {**configuration, **credentials}


def _connect_args(configuration: dict) -> dict:
    ssl_mode = configuration["ssl_mode"]
    connect_args = {"connect_timeout": 8}
    if ssl_mode == "DISABLED":
        connect_args["ssl_disabled"] = True
    elif ssl_mode == "REQUIRED":
        connect_args["ssl"] = {"check_hostname": False}
    elif ssl_mode == "VERIFY_CA":
        connect_args["ssl_verify_cert"] = True
    elif ssl_mode == "VERIFY_IDENTITY":
        connect_args["ssl_verify_cert"] = True
        connect_args["ssl_verify_identity"] = True
    return connect_args


def _engine_fingerprint(configuration: dict) -> str:
    return hashlib.sha256(
        json.dumps(configuration, sort_keys=True, ensure_ascii=False).encode("utf-8")
    ).hexdigest()


def _engine_for(configuration: dict) -> Engine:
    fingerprint = _engine_fingerprint(configuration)
    with _ENGINE_LOCK:
        engine = _ENGINES.get(fingerprint)
        if engine is None:
            engine = create_engine(
                URL.create(
                    "mysql+pymysql",
                    username=configuration["username"],
                    password=configuration["password"],
                    host=configuration["host"],
                    port=int(configuration["port"]),
                    database=configuration["database"],
                ),
                connect_args=_connect_args(configuration),
                pool_pre_ping=True,
                pool_recycle=300,
                hide_parameters=True,
            )
            _ENGINES[fingerprint] = engine
        return engine


def invalidate_mysql_store_cache() -> None:
    """Clear the cached active MySQL store so the next lookup reloads configuration."""
    with _STORE_CACHE_LOCK:
        _STORE_CACHE["key"] = None
        _STORE_CACHE["store"] = None


def _configuration_cache_key():
    path = Path(CONFIGURATION_FILE)
    try:
        stat = path.stat()
        return (str(path), stat.st_mtime_ns, stat.st_size)
    except OSError:
        return (str(path), None, None)


def active_mysql_store() -> "MySQLJSONStore | None":
    cache_key = _configuration_cache_key()
    with _STORE_CACHE_LOCK:
        if _STORE_CACHE["key"] == cache_key:
            return _STORE_CACHE["store"]
    configuration = _active_mysql_configuration()
    store = MySQLJSONStore(configuration) if configuration else None
    with _STORE_CACHE_LOCK:
        if _configuration_cache_key() == cache_key:
            _STORE_CACHE["key"] = cache_key
            _STORE_CACHE["store"] = store
    return store


class MySQLJSONStore:
    def __init__(self, configuration: dict, engine: Engine | None = None):
        self.configuration = dict(configuration)
        self.engine = engine or _engine_for(self.configuration)
        self._fingerprint = (
            _engine_fingerprint(self.configuration) if engine is None else None
        )
        self._doc_cache_lock = threading.Lock()
        self._doc_cache: dict[str, tuple[float, object]] = {}

    _DOC_CACHE_TTL_SECONDS = 2.0
    _DOC_CACHE_MISSING = object()

    def _cache_get(self, document_key: str):
        if self.engine.dialect.name != "mysql" or in_write_unit_of_work():
            return None
        with self._doc_cache_lock:
            entry = self._doc_cache.get(document_key)
            if entry is None:
                return None
            ts, value = entry
            if time.monotonic() - ts > self._DOC_CACHE_TTL_SECONDS:
                self._doc_cache.pop(document_key, None)
                return None
            return value

    def _cache_set(self, document_key: str, value) -> None:
        if self.engine.dialect.name != "mysql" or in_write_unit_of_work():
            return
        stored = self._DOC_CACHE_MISSING if value is self._DOC_CACHE_MISSING else deepcopy(value)
        with self._doc_cache_lock:
            self._doc_cache[document_key] = (time.monotonic(), stored)

    def _cache_invalidate(self, document_key: str | None = None) -> None:
        with self._doc_cache_lock:
            if document_key is None:
                self._doc_cache.clear()
            else:
                self._doc_cache.pop(document_key, None)

    @staticmethod
    def document_id(document_key: str) -> str:
        return hashlib.sha256(document_key.encode("utf-8")).hexdigest()

    def ensure_schema(self) -> None:
        if self._fingerprint and self._fingerprint in _SCHEMA_READY:
            return
        try:
            _METADATA.create_all(self.engine, checkfirst=True)
            if self.engine.dialect.name == "mysql":
                with self.engine.connect() as connection:
                    table_engine = connection.execute(text(
                        "SELECT ENGINE FROM information_schema.tables "
                        "WHERE TABLE_SCHEMA = DATABASE() AND TABLE_NAME = 'application_json_documents'"
                    )).scalar_one_or_none()
                if str(table_engine).casefold() != "innodb":
                    raise ValueError("MySQL application storage must use InnoDB for safe transactional updates.")
            if self._fingerprint:
                _SCHEMA_READY.add(self._fingerprint)
        except SQLAlchemyError as exc:
            raise ValueError(
                f"MySQL application storage could not be initialized ({type(exc).__name__})."
            ) from None

    def get_document(self, document_key: str, default=None):
        cached = self._cache_get(document_key)
        if cached is self._DOC_CACHE_MISSING:
            return default
        if cached is not None:
            return deepcopy(cached)
        if self.engine.dialect.name != "mysql":
            self.ensure_schema()
        statement = select(_DOCUMENTS.c.document_id, _DOCUMENTS.c.payload).where(
            _DOCUMENTS.c.document_id == self.document_id(document_key)
        )
        try:
            with document_connection(self) as connection:
                row = connection.execute(statement).one_or_none()
        except SQLAlchemyError as exc:
            raise ValueError(
                f"MySQL data could not be read ({type(exc).__name__})."
            ) from None
        if row is None:
            self._cache_set(document_key, self._DOC_CACHE_MISSING)
            return default
        self._cache_set(document_key, row.payload)
        return row.payload

    def has_document(self, document_key: str) -> bool:
        cached = self._cache_get(document_key)
        if cached is self._DOC_CACHE_MISSING:
            return False
        if cached is not None:
            return True
        if self.engine.dialect.name != "mysql":
            self.ensure_schema()
        statement = select(_DOCUMENTS.c.document_id).where(
            _DOCUMENTS.c.document_id == self.document_id(document_key)
        )
        try:
            with document_connection(self) as connection:
                exists = connection.execute(statement).scalar_one_or_none() is not None
        except SQLAlchemyError as exc:
            raise ValueError(
                f"MySQL data could not be checked ({type(exc).__name__})."
            ) from None
        if not exists:
            self._cache_set(document_key, self._DOC_CACHE_MISSING)
        return exists

    def save_document(self, document_key: str, payload) -> None:
        self._cache_invalidate(document_key)
        try:
            json.dumps(payload, allow_nan=False)
        except (TypeError, ValueError) as exc:
            raise ValueError("MySQL application data must be valid JSON.") from exc
        if self.engine.dialect.name != "mysql":
            self.ensure_schema()
        values = {
            "document_id": self.document_id(document_key),
            "document_key": document_key,
            "payload": payload,
        }
        try:
            with document_connection(self, write=True) as connection:
                existing_key = connection.execute(
                    select(_DOCUMENTS.c.document_key).where(
                        _DOCUMENTS.c.document_id == values["document_id"]
                    )
                ).scalar_one_or_none()
                if existing_key is not None and existing_key != document_key:
                    raise ValueError("MySQL application storage key collision detected.")
                if self.engine.dialect.name == "mysql":
                    statement = mysql_insert(_DOCUMENTS).values(**values)
                    statement = statement.on_duplicate_key_update(
                        document_key=statement.inserted.document_key,
                        payload=statement.inserted.payload,
                        updated_at=func.current_timestamp(),
                    )
                    connection.execute(statement)
                else:
                    existing = connection.execute(
                        select(_DOCUMENTS.c.document_id).where(
                            _DOCUMENTS.c.document_id == values["document_id"]
                        )
                    ).scalar_one_or_none()
                    if existing:
                        connection.execute(
                            update(_DOCUMENTS)
                            .where(_DOCUMENTS.c.document_id == values["document_id"])
                            .values(document_key=document_key, payload=payload)
                        )
                    else:
                        connection.execute(insert(_DOCUMENTS).values(**values))
        except SQLAlchemyError as exc:
            raise ValueError(
                f"MySQL data could not be saved ({type(exc).__name__})."
            ) from None

    def list_documents(self) -> list[tuple[str, object]]:
        if self.engine.dialect.name != "mysql":
            self.ensure_schema()
        try:
            with document_connection(self) as connection:
                rows = connection.execute(
                    select(_DOCUMENTS.c.document_key, _DOCUMENTS.c.payload)
                ).all()
        except SQLAlchemyError as exc:
            raise ValueError(
                f"MySQL data could not be listed ({type(exc).__name__})."
            ) from None
        return [(key, payload) for key, payload in rows]

    def import_documents(self, documents: list[tuple[str, object]]) -> None:
        """Import without replacing non-empty target data."""
        self._cache_invalidate()
        if self.engine.dialect.name != "mysql":
            self.ensure_schema()
        try:
            with document_connection(self, write=True) as connection:
                existing_rows = connection.execute(
                    select(_DOCUMENTS.c.document_id, _DOCUMENTS.c.document_key, _DOCUMENTS.c.payload)
                ).all()
                existing = {row.document_id: row for row in existing_rows}
                additions = []
                updates = []
                for document_key, payload in documents:
                    document_id = self.document_id(document_key)
                    target = existing.get(document_id)
                    if target is None:
                        additions.append({
                            "document_id": document_id,
                            "document_key": document_key,
                            "payload": payload,
                        })
                    elif target.document_key != document_key:
                        raise ValueError("MySQL application storage key collision detected.")
                    elif target.payload != payload and target.payload in ([], {}) and payload:
                        updates.append((document_id, payload))
                    elif target.payload != payload and payload:
                        raise ValueError(
                            f"MySQL already contains different data for {Path(document_key).name}; "
                            "nothing was overwritten."
                        )
                if additions:
                    connection.execute(insert(_DOCUMENTS), additions)
                for document_id, payload in updates:
                    connection.execute(
                        update(_DOCUMENTS)
                        .where(_DOCUMENTS.c.document_id == document_id)
                        .values(payload=payload, updated_at=func.current_timestamp())
                    )
        except SQLAlchemyError as exc:
            raise ValueError(
                f"MySQL data migration failed ({type(exc).__name__}); "
                "the current storage remains active."
            ) from None
