import time
from data.fetcher import fetch_forex_data
from data.alpha_fetcher import fetch_alpha_forex
from data.validator import validate_prices

def main():
    while True:
        yahoo_data = fetch_forex_data("EURUSD=X")
        alpha_data = fetch_alpha_forex("EUR", "USD")
        
        is_valid, info = validate_prices(yahoo_data, alpha_data)
        
        print("\n--- PRICE CHECK ---")
        print(info)
        
        if is_valid:
            print("✅ Data confirmed — safe to analyze")
        else:
            print("⚠️ Data mismatch — skipping analysis")
        
        time.sleep(60)

if __name__ == "__main__":
    main()