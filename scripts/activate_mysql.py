import sys
from pathlib import Path
_ROOT = Path(__file__).resolve().parents[1]
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

import getpass
import json
import os
import tempfile
from datetime import datetime, timezone

import pymysql

from backend.data_paths import DEFAULT_DATA_DIR
from backend.database.mysql_json_store import invalidate_mysql_store_cache

config_file = DEFAULT_DATA_DIR / "database_configurations.json"

host = input("MySQL server IP: ").strip()
username = input("MySQL username: ").strip()
password = getpass.getpass("MySQL password: ")

database = "gen_ai_evaluator_test"

# Verify connection before changing configuration.
connection = pymysql.connect(
    host=host,
    port=3306,
    user=username,
    password=password,
    database=database,
    ssl={"check_hostname": False},
    connect_timeout=8,
)

try:
    with connection.cursor() as cursor:
        cursor.execute("SELECT DATABASE()")
        print("Connected to:", cursor.fetchone()[0])
finally:
    connection.close()

# Read existing local configuration.
records = json.loads(config_file.read_text(encoding="utf-8-sig"))

if not isinstance(records, list):
    raise ValueError("Invalid configuration format.")

if len(records) != 1 or records[0].get("profile_type") != "mysql":
    raise ValueError("Unexpected configuration profiles. No changes made.")

# Replace only the local MySQL connection settings.
records[0].pop("credentials_encrypted", None)
records[0].update({
    "configuration": {
        "host": host,
        "port": 3306,
        "database": database,
        "ssl_mode": "REQUIRED",
    },
    "credentials": {
        "username": username,
        "password": password,
    },
    "active": True,
    "status": "success",
    "tested_at": datetime.now(timezone.utc).isoformat(),
})

# Atomically replace the local configuration file.
temporary_path = None

try:
    with tempfile.NamedTemporaryFile(
        mode="w",
        encoding="utf-8",
        dir=config_file.parent,
        suffix=".tmp",
        delete=False,
    ) as temporary:
        temporary_path = temporary.name
        json.dump(records, temporary, indent=2)
        temporary.flush()
        os.fsync(temporary.fileno())

    os.replace(temporary_path, config_file)
    invalidate_mysql_store_cache()
finally:
    if temporary_path and os.path.exists(temporary_path):
        os.unlink(temporary_path)

print("SUCCESS: MySQL configuration activated.")
print("Shared database records were not modified.")