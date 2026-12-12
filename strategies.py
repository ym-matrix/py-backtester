import pandas as pd

def sma_crossover(df,fast,slow):
    """Returns the position column: 1 = holding, 0 = cash."""
    sma_fast=df["close"].rolling(20).mean()
    sma_slow=df["close"].rolling(50).mean()
    df["signal"] = (df["sma_20"] > df["sma_50"]).astype(int)
    return df["signal"].shift(1).fillna(0)



