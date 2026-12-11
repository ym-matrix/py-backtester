CREATE TABLE IF NOT EXISTS instruments(
    ticker TEXT PRIMARY KEY,
    asset TEXT,
    exchange TEXT
);

CREATE TABLE IF NOT EXISTS market_data(
    open REAL,
    close REAL,
    high REAL,
    low REAL,
    date TEXT NOT NULL,
    volume INTEGER,
    ticker TEXT NOT NULL,
    primary key(ticker,date),
    FOREIGN KEY(ticker) REFERENCES instruments(ticker)

);

CREATE TABLE IF NOT EXISTS backtest_run(
    run_id INTEGER PRIMARY KEY AUTOINCREMENT,
    initial_capital REAL,
    final_capital REAL,
    start_date TEXT,
    end_date TEXT,
    strategy_name TEXT NOT NULL,
    CAGR REAL,
    sharpe_ratio REAL, 
    params TEXT,
    fee_pct REAL,
    ticker TEXT NOT NULL,
    max_drawdown REAL,
    num_trades INTEGER,
    risk_free_rate REAL,
    win_rate REAL,
    total_return  REAL,
    FOREIGN KEY (ticker) REFERENCES instruments (ticker)
);

    CREATE TABLE IF NOT EXISTS trade(
        trade_id INTEGER PRIMARY KEY AUTOINCREMENT,
        entry_price REAL,
        exit_price REAL,
        entry_date TEXT,
        exit_date TEXT,
        profit_loss REAL,
        run_id INTEGER,
        quantity INTEGER,
        FOREIGN KEY (run_id) REFERENCES backtest_run(run_id)
    );

    CREATE TABLE IF NOT EXISTS equity_curve(
        run_id INTEGER NOT NULL ,
        date TEXT NOT NULL,
        equity REAL,
        drawdown REAL,
        PRIMARY KEY(run_id,date),
        FOREIGN KEY (run_id) REFERENCES backtest_run(run_id)
    );