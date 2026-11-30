import getpass
import pymysql

host = input("MySQL server IP: ").strip()
password = getpass.getpass("MySQL password: ")

try:
    connection = pymysql.connect(
        host=host,
        port=3306,
        user="genai_teammate",
        password=password,
        database="gen_ai_evaluator_test",
        ssl={"check_hostname": False},
        connect_timeout=8,
    )

    print("SUCCESS: Connected to MySQL!")
    connection.close()

except pymysql.MySQLError as error:
    print("MySQL error code:", error.args[0])
    print("MySQL error message:", error.args[1] if len(error.args) > 1 else str(error))