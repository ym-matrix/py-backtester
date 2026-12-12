import pandas as pd
from metrics import compute_all, daily_drawdown
from strategies import sma_crossover

TRADE_COLUMNS=["entry_date","exit_date","quantity","pnl","entry_price","exit_price"]

def extract_trades(fee_pct,df):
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

def run_backtester(prices,initial_capital=100000,fast=20,slow=50,
                    fee_pct=0.001,risk_free_rate=0.0):

    df = prices.sort_values("date").reset_index(drop=True)

    df["Position"]=sma_crossover(df,fast,slow)
    df["ret"]=df["close"].pct_change().fillna(0)
    df["trade_flag"]=df["Position"].diff().abs().fillna(df["Positon"].abs())
    df["Strategy_ret"]=df["Position"]*df["ret"]-df["trade_flag"]*fee_pct
    df["equity"] = initial_capital * (1 + df["strategy_ret"]).cumprod()
    df["drawdown"] = daily_drawdown(df["equity"])

    trades = extract_trades(df, fee_pct)
    stats = compute_all(df["equity"], risk_free_rate, pnl=trades["profit_loss"])
    return df, trades, stats


        
