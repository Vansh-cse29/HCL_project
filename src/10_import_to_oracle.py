
import os
from pathlib import Path

import pandas as pd
import oracledb
from dotenv import load_dotenv

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

CSV_PATH = BASE_DIR / "data/processed/creditcard_cleaned.csv"

# Read dataset
df = pd.read_csv(CSV_PATH)

print("Total CSV Records:", len(df))

# Columns: Time, V1-V28, Amount, Class
columns = list(df.columns)

column_names = ", ".join(columns)
placeholders = ", ".join(
    f":{i + 1}" for i in range(len(columns))
)

insert_query = f"""
INSERT INTO CREDIT_CARD_TRANSACTIONS
({column_names})
VALUES ({placeholders})
"""

connection = None
cursor = None

try:
    connection = oracledb.connect(
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT")),
        service_name=os.getenv("DB_SERVICE")
    )

    cursor = connection.cursor()

    print("Connected to Oracle Database!")

    # Avoid accidentally importing the same dataset twice
    cursor.execute(
        "SELECT COUNT(*) FROM CREDIT_CARD_TRANSACTIONS"
    )

    existing_count = cursor.fetchone()[0]

    if existing_count > 0:
        print("Table already contains", existing_count, "records.")
        print("Import skipped to prevent duplicate loading.")

    else:
        batch_size = 2000
        imported = 0

        for start in range(0, len(df), batch_size):
            batch = df.iloc[start:start + batch_size]

            records = [
                tuple(row)
                for row in batch.itertuples(index=False, name=None)
            ]

            cursor.executemany(insert_query, records)

            imported += len(records)
            print(f"Imported {imported}/{len(df)} records")

        connection.commit()

        print("\nDataset imported successfully!")

    cursor.execute(
        "SELECT COUNT(*) FROM CREDIT_CARD_TRANSACTIONS"
    )

    print("Total Oracle Records:", cursor.fetchone()[0])

except Exception as error:
    if connection:
        connection.rollback()

    print("Import Failed!")
    print(error)

finally:
    if cursor:
        cursor.close()

    if connection:
        connection.close()
