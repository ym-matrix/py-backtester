import numpy as np
import pandas as pd

TRADING_DAYS=252


def total_return(equity:pd.Series) -> float:
    """
    Calculates the total return of the equity series.

    """
    if len(equity)<2:
        raise ValueError("Equity series must have two data points to calculate results.")
   
    overall_return=(equity.iloc[-1]/(equity.iloc[0]-1))
    return overall_return

def CAGR(equity:pd.Series) -> float:
    """
    Calculates the Compound Annual Growth rate of the equity series.)
    """
    if len(equity)<2:
        raise ValueError("Equity must have two data points to calculate results.")

    year=len(equity)/TRADING_DAYS
    CAGR=(equity.iloc[-1]/equity.iloc[0])**(1/year)-1
    return CAGR
   

