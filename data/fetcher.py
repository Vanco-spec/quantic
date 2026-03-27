import yfinance as yf
import pandas as pd

def fetch_forex_data(pair="EURUSD=X", interval="5m", period="1d"):
    """
    Fetch forex data from Yahoo Finance
    
    Args:
        pair (str): Forex pair (e.g. EURUSD=X)
        interval (str): Timeframe (1m, 5m, 15m, 1h)
        period (str): Duration (1d, 5d, 1mo)
    
    Returns:
        pandas.DataFrame
    """
    
    data = yf.download(
        tickers=pair,
        interval=interval,
        period=period,
        progress=False
    )
    
    # Clean data
    data = data.dropna()
    
    return data