import os
import time

import mysql.connector
from dotenv import load_dotenv

load_dotenv()


def get_db_connection(retries=3):
    """Create a fresh MySQL connection, retrying if the host drops it."""
    last_error = None
    for attempt in range(retries):
        try:
            return mysql.connector.connect(
                host=os.getenv("DB_HOST"),
                port=int(os.getenv("DB_PORT")),
                user=os.getenv("DB_USER"),
                password=os.getenv("DB_PASSWORD"),
                database=os.getenv("DB_NAME"),
                connection_timeout=10,
            )
        except mysql.connector.Error as error:
            last_error = error
            if attempt < retries - 1:
                time.sleep(1)
    raise last_error


connection = get_db_connection()
cursor = connection.cursor()

print("Database Connected Successfully!")
