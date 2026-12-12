import sqlite3
from pathlib import Path
import pandas as pd
import json


BASE_DIR=Path(__file__).parent
SCHEMA_PATH=BASE_DIR/"schema.sql"


def get_connection(db_name):

    try:
        connection = sqlite3.connect(db_name)
        connection.execute("PRAGMA foreign_keys=ON")
        return connection
    except Exception as e:
        print("ERROR: {}".format(e))
        raise

def create_table(connection):
    sql=SCHEMA_PATH.read_text()

    cursor=connection.cursor()
    connection.executescript(sql)
    connection.commit()

def main():
    connection=get_connection("Stocks.db")
    try:
        create_table(connection)

    finally:
        connection.close()

if __name__=="__main__":
     main()

def get_tickers(connection):
    rows=connection.execute("SELECT DISTINCT ticker FROM market_data ORDER BY ticker").fetchall()
    for r in rows:
        return r[0]
    

def get_prices(connection,ticker):
    return pd.read_sql(
        "SELECT date,open,close,high,low,volume "
        "FROM market_data WHERE ticker = ? ORDER BY date",
        connection,
        params=(ticker,),
    )
