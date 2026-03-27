def validate_prices(yahoo_df, alpha_df, tolerance=0.0005):
    """
    Compare latest close prices from two sources
    """
    
    if yahoo_df is None or alpha_df is None:
        return False, None
    
    yahoo_price = yahoo_df["Close"].iloc[-1]
    alpha_price = alpha_df["Close"].iloc[-1]
    
    difference = abs(yahoo_price - alpha_price)
    
    is_valid = difference < tolerance
    
    return is_valid, {
        "yahoo": yahoo_price,
        "alpha": alpha_price,
        "difference": difference
    }