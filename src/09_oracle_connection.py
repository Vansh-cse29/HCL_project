
import os
import oracledb
from dotenv import load_dotenv

# Load .env file
load_dotenv()

try:
    connection = oracledb.connect(
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT")),
        service_name=os.getenv("DB_SERVICE")
    )

    print("Oracle Database Connected Successfully!")

    cursor = connection.cursor()

    cursor.execute("SELECT USER FROM DUAL")
    print("Connected User:", cursor.fetchone()[0])

    cursor.execute(
        "SELECT SYS_CONTEXT('USERENV', 'CON_NAME') FROM DUAL"
    )
    print("Database:", cursor.fetchone()[0])

    cursor.close()
    connection.close()

    print("Connection Closed Successfully!")

except oracledb.Error as error:
    print("Database Connection Failed!")
    print(error)
