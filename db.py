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

def save_run(connection,ticker,initial_capital,final_capital,fee_pct,strategy_name,sharpe_ratio,
             params,entry_date,exit_date,max_drawdown,num_trades,risk_free_rate,win_rate,total_return,
             df,stats,trades):

    cursor=connection.execute(
        """INSERT INTO backtest_run
           (ticker, strategy_name, params, entry_date, exit_date, initial_capital,
            final_capital, fee_pct, risk_free_rate, total_return, cagr,
            sharpe_ratio, max_drawdown, win_rate, num_trades)
           VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
        (ticker,strategy_name,json.dumps(params),
        df["date"].iloc[0],df["date"].iloc[-1],
        initial_capital,stats["final_capital"],fee_pct,stats["risk_free_rate"],
        stats["total_return"],stats["CAGR"],stats["sharpe_ratio"],
        stats["max_drawdown"],stats["win_rate"],stats["num_trades"]),
    )
    run_id=cursor.lastrowid

    connection.executemany(
        """INSERT INTO trade
           (run_id,entry_date,exit_date,entry_price,exit_price,quantity,pnl)
           VALUES (?,?,?,?,?,?,?)""",
        ((run_id,t.entry_date,t.exit_date,float(t.entry_price),float(t.exit_price),
        float(t.quantity),float(t.pnl)) for t in trades.itertuples()),
    )
    connection.executemany(
        """INSERT INTO equity_curve
        (run_id,date,equity,drawdown)
        VALUES (?,?,?,?)""",
        [(run_id, d, float(e), float(dd))
         for d, e, dd in zip(df["date"], df["equity"], df["drawdown"])],
    )
    return run_id


def add_instruments(connection,ticker,asset='equity',exchange='NSE'):
    connection.execute(
    """INSERT INTO instruments
    (ticker,asset,exchange)
    VALUES (?,?,?)"""
    [(ticker,asset,exchange)]
    )
    connection.commit()

def insert_prices(connection,df):
    rows = [
        (row["ticker"], row["date"], row["open"], row["close"],
         row["high"], row["low"], row["volume"])
        for row in df.iterrows()
    ]
    connection.executemany(
        """INSERT OR IGNORE INTO market_data
        (ticker,date,open,close,high,low,volume)
        VALUES (?,?,?,?,?,?,?)""",
        rows,
    )
    connection.commit()