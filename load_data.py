import pathlib as Path
import pandas as pd
from db import get_connection,add_instruments,insert_prices

BASE_DIR=Path(__file__).parent  
DATA_DIR=BASE_DIR/'stocks.data'

def load(connection,path):
    ticker=path.stem
    df=pd.read_csv(path)

    df.columns=[c.strip().lower().replace(" ","_") for c in df.columns]
    
    df["date"]=pd.to_datetime(df['date']).dt.strftime("%Y-%m-%d")

    df["ticker"]=ticker

    df = df.dropna(subset=["open", "high", "low", "close", "volume"])
    df = df[["ticker", "date", "open", "high", "low", "close", "volume"]]

    add_instruments(connection,ticker)
    insert_prices(connection,df)
    print(f"{ticker}: loaded {len(df)}rows")

def main():
    files=sorted(DATA_DIR.glob("*.csv"))
    if not files:
        print("No CSV files found in {DATA_DIR}")
        return 

    connection=get_connection()
    try:
       for Path in files:
           load()

    finally:
        connection.close()

    if __name__=='__main__':
        main()
           





