
import os
from pathlib import Path

import pandas as pd
import oracledb
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

connection = oracledb.connect(
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT")),
    service_name=os.getenv("DB_SERVICE")
)

queries = {
    "Transaction Summary": """
        SELECT CLASS, COUNT(*) AS TOTAL
        FROM CREDIT_CARD_TRANSACTIONS
        GROUP BY CLASS
        ORDER BY CLASS
    """,

    "Average Amount": """
        SELECT CLASS, ROUND(AVG(AMOUNT), 2) AS AVG_AMOUNT
        FROM CREDIT_CARD_TRANSACTIONS
        GROUP BY CLASS
        ORDER BY CLASS
    """,

    "Top Fraud Transactions": """
        SELECT TRANSACTION_ID, AMOUNT, TIME
        FROM CREDIT_CARD_TRANSACTIONS
        WHERE CLASS = 1
        ORDER BY AMOUNT DESC
        FETCH FIRST 10 ROWS ONLY
    """
}

report_path = BASE_DIR / "reports" / "oracle_fraud_report.xlsx"
report_path.parent.mkdir(parents=True, exist_ok=True)

try:
    with pd.ExcelWriter(report_path, engine="openpyxl") as writer:
        for sheet_name, query in queries.items():
            cursor = connection.cursor()
            try:
                cursor.execute(query)

                columns = [col[0] for col in cursor.description]
                rows = cursor.fetchall()

                df = pd.DataFrame(rows, columns=columns)

                print(f"\n--- {sheet_name} ---")
                print(df.to_string(index=False))

                df.to_excel(
                    writer,
                    sheet_name=sheet_name,
                    index=False
                )
            finally:
                cursor.close()

    print("\nExcel report generated successfully!")
    print("Saved to:", report_path)

finally:
    connection.close()
