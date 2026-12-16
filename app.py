import streamlit as st
import pandas as pd

from backtest import run_backtest
from db import get_connection, get_prices, get_tickers, save_run
from metrics import compute_all

st.set_page_config("Backtest lab")
st.title("Backtest lab")
st.caption("SMA crossover backtester with SQLite storage")

connection=get_connection("Stocks.db")
tickers = get_tickers(connection)

if not tickers:
    st.warning("No price data found. Run `python load_data.py` first.")
    connection.close()
    st.stop()

with st.sidebar:
    st.header("Settings")
    ticker=st.selectbox('stocks',tickers)
    inital_capital=st.number_input("Initial capital(₹)",min_value=1000,value=100000,step=10000)
    fast=st.number_input("Fast SMA days",min_value=2,value=20,step=1)
    slow=st.number_input("Slow SMA days",min_value=3,value=50,step=1)
    fee=st.number_input("Fee percentage (%)",min_value=0.0 ,max_value=5.0,value=0.1,step=0.05)
    rf_rate = st.number_input("Risk free rate (% year)", min_value=0.0, max_value=20.0, value=6.5, step=0.1)

run_clicked=st.button("Run Backtest")

fee_pct=fee/100
risk_free_rate=rf_rate/100

if run_clicked:
    if fast>=slow:
        st.error("Fast SMA must be less than SLOW SMA")
    else:
        
