import sqlite3
from pathlib import Path

BASE_DIR=Path(__file__).parent
SCHEMA_PATH=BASE_DIR/"schema.sql"


def get_connection(db_name):
    try:
        connection = sqlite3.connect(db_name)
        return connection
    except Exception as e:
        print("ERROR: {}".format(e))
        raise

def create_table(connection):
    sql=SCHEMA_PATH.read._text()
    try:
        cursor=connection.cursor()
        cursor.executescript(sql)
    except Exception as e:
        print("ERROR: {}".format(e))
        raise

def main():
    connection=get_connection("backtester.db")
    try:
        create_table(connection)
    except Exception as e:
        print(f"ERROR: {e}")
        raise

    finally:
        connection.close()

    if __name__=="__main__":
        main()
