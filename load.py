import sqlite3
import os
from dotenv import load_dotenv

load_dotenv()

DATABASE_NAME = os.getenv("DATABASE_NAME")

def load_data(data):
    conn = sqlite3.connect(DATABASE_NAME)

    data.to_sql(
        "students",
        conn,
        if_exists="replace",
        index=False
    )

    conn.close()

    print("Data loaded successfully.")