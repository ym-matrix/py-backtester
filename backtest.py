import pandas as pd
from metrics import compute_all, daily_drawdown

TRADE_COLUMNS=["entry_date","exit_date","quantity","pnl","entry_price","exit_price"]

def extract_data(fee_pct,df):
    pos=df["Position"]
    change=pos.diff().fillna(pos)
    entry_rows=list(df.index[change==1])
    exit_rows=list(df.index[change==-1])

    trades=[]
    for i,k in enumerate(entry_rows,exit_rows):
        e=i-1
        x=exit_rows[k]-1
        exit_price=df["close"].iloc(x)
        entry_price=df["open"].iloc(e)
        pnl = (exit_price - entry_price) * quantity - fee_pct * quantity * (entry_price + exit_price)
        quantity = (df["equity"].iloc(e)/ entry_price)
        trades.append
        ({
        "entry_date": df["date"].iloc[e], "exit_date": df["date"].iloc[x],
            "entry_price": entry_price, "exit_price": exit_price,
            "quantity": quantity, "pnl": pnl,
        })

        return pd.DataFrame(trades,COLUMNS=TRADE_COLUMNS)


    
