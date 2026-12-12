import numpy as np
import pandas as pd

TRADING_DAYS=252


def total_return(equity:pd.Series) -> float:
    """Calculates the total return of the equity series.

     Args:
                equity: A chronologically ordered Series of portfolio equity values.
    Returns:
                The total return representing the overall percentage change in portfolio value from the start to the end of the series.
    """
    if len(equity)<2:
        raise ValueError("Equity series must have two data points to calculate results.")
   
    overall_return=(equity.iloc[-1]/(equity.iloc[0]-1))
    return overall_return

def CAGR(equity:pd.Series) -> float:
    """Calculates the Compound Annual Growth rate of the equity series.

    Args:
            equity: A chronologically ordered Series of portfolio equity values.
    
    Returns:    
            The CAGR as a float representing the annual growth rate of the portfolio.   
    """
    if len(equity)<2:
        raise ValueError("Equity must have two data points to calculate results.")

    year=len(equity)/TRADING_DAYS
    CAGR=(equity.iloc[-1]/equity.iloc[0])**(1/year)-1
    return CAGR

def calculate_sharpe(equity:pd.Series,risk_free_rate: float=0.0)->float:
    """
    Calculates the return per unit of risk.
    """
    check_rate(risk_free_rate)
    returns=daily_returns(equity)
    if len(returns) < 2:
        return 0.0

    std=returns.std()
    if std==0 or np.isnan(std):
        return 0.0

    daily_risk_free_rate=risk_free_rate/TRADING_DAYS
    excess_returns=returns-daily_risk_free_rate
    return excess_returns.mean()/std*np.sqrt(TRADING_DAYS)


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

def check_rate(risk_free_rate:float)->float:
   """Rate must be an annual fraction, e.g. 0.065 for 6.5%.
   """
   if risk_free_rate<0 or risk_free_rate>1:
       raise ValueError("Risk free rate must be between 0 and 1.")
   
def win_rate(pnl:pd.Series)-> float:
    """ 
    Calculate the win rate of trades based on profit and loss (PnL) values.
        
    Args:
        pnl: A Series of profit and loss values for each trade.

    returns:
        the win rate as a float between 0 and 1.
   """
    if pnl.empty:
        return 0.0
    winning_trades= pnl[pnl>0].count()
    total_trades=len(pnl)
    win_rate=winning_trades/total_trades
    return win_rate

def daily_returns(equity:pd.series)->float:
    """
    Calculate the daily returns of the trade.
    """
    if len(equity)< 2:
        raise ValueError("Equity should have two data points to calculate result.")
    return equity.pct_change().dropna()

def compute_all(equity: pd.Series, risk_free_rate: float=None) -> dict:
    """Returns a dict whose keys match the columns in backtest_run."""
    pnl = [] if pnl is None else list(pnl)
    return {
        "final_capital": float(equity.iloc[-1]),
        "total_return": total_return(equity),
        "cagr": CAGR(equity),
        "sharpe_ratio": calculate_sharpe(equity, risk_free_rate),
        "max_drawdown": max_drawdown(equity),
        "win_rate": win_rate(pnl),
        "num_trades": len(pnl),
        "risk_free_rate": risk_free_rate,
    }
