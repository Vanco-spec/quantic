import requests
import pandas as pd

API_KEY = "C05IJ9H6BXZHUTBW"

def fetch_alpha_forex(from_symbol="EUR", to_symbol="USD", interval="5min"):
    """
    Fetch forex data from Alpha Vantage
    """
    
    url = (
        f"https://www.alphavantage.co/query?"
        f"function=FX_INTRADAY"
        f"&from_symbol={from_symbol}"
        f"&to_symbol={to_symbol}"
        f"&interval={interval}"
        f"&apikey={API_KEY}"
    )
    
    response = requests.get(url).json()
    
    # Extract time series key dynamically
    key = f"Time Series FX ({interval})"
    
    if key not in response:
        print("Error fetching Alpha Vantage data:", response)
        return None
    
    data = response[key]
    
    # Convert to DataFrame
    df = pd.DataFrame.from_dict(data, orient="index")
    
    # Rename columns
    df.columns = ["Open", "High", "Low", "Close"]
    
    # Convert types
    df = df.astype(float)
    
    # Convert index to datetime
    df.index = pd.to_datetime(df.index)
    
    # Sort ascending
    df = df.sort_index()
    
    return df