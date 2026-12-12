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

def daily_drawdown(equity:pd.Series)->float:
    """Calculate the daily percentage drawdown from the running peak equity.

    Args:
        equity: A chronologically ordered Series of portfolio equity values.

    Returns:
        A Series of daily drawdown values expressed as negative decimals
        (e.g., -0.20 represents a 20% drop from the prior peak).

    Raises:
        ValueError: If the equity Series is empty or contains non-positive values.
    """
    if equity.empty:
        return 0.0
    peak=equity.cummax()
    drawdown=(equity-peak)/peak
    return drawdown
    
def max_drawdown(equity:pd.Series):
    """Calculate the maximum peak-to-trough drawdown of an equity curve.

    Args:
        equity: A chronologically ordered Series of portfolio equity values.

    Returns:
        The worst drawdown across the entire period as a negative float
        (e.g., -0.25 represents a 25% maximum drawdown).
    """
    max_drawdown=daily_drawdown(equity).min()
    return max_drawdown


