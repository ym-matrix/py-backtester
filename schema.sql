CREATE TABLE IF NOT EXISTS instruments(
    symbol TEXT PRIMARY KEY,
    asset TEXT,
    exchange TEXT,
    ticker TEXT
)

CREATE TABLE IF NOT EXISTS market_data(
    open REAL,
    close REAL,
    data_id INTEGER PRIMARY KEY AUTOINCREMENT,
    high REAL,
    low REAL,
    timestamp INTEGER,
    volume INTEGER,
    symbol TEXT,
    primary key(symbol,timestamp)
    FORIEGN KEY(symbol) REFERENCES intsruments(symbol)

)

CREATE TABLE IF NOT EXISTS backtest_run(
    run_id INTEGER PRIMARY KEY AUTOINCREMENT,
    initial_capital REAL,
    final_capital REAL,
    start_date INTEGER,
    end_date INTEGER,
    strategy_name TEXT,
    CAGR REAL,
    sharpe_ratio REAL 
    symbol TEXT,
    FOREIGN KEY (symbol) REFERENCES instuments (symbol)
)

    CREATE TABLE IF NOT EXISTS trade(
        trade_id INTEGER PRIMARY KEY AUTOINCREMENT,
        entry_price REAL,
        exit_price REAL,
        entry_timestamp INTEGER,
        exit_timestamp INTEGER,        
        profit_loss REAL,
    )