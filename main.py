from backtest import run_backtest
from db import get_connection,get_tickers,get_prices,save_run

initial_capital=1000000
fee_pct=0.001
FAST,SLOW=20,50
risk_free_rate=0.065
db_name="Stocks.db"

def main():
    connection=get_connection(db_name)
    try:
        tickers = get_tickers(connection)
        if not tickers:
            print("No price data found. Run load_data.py first.")
            return

        for ticker in tickers:
            prices=get_prices(connection,ticker)
            if len(prices)<SLOW:
                print(f"Skipping {ticker}, not enough data.")
                return

            df,trades,stats=run_backtest(prices,initial_capital=100000,fast=20,slow=50,
                    fee_pct=0.001,risk_free_rate=0.0)

            run_id=save_run(connection,ticker,initial_capital,fee_pct,"sma_crossover",{'fast': FAST,'slow':SLOW},
                            df,stats,trades)

    finally:
        connection.close()

if __name__=="__main__":
    main()

        

        
        
        
        

    

