API_KEY = "bmde0ELC"
CLIENT_ID = "aacd619391"
PASSWORD = "2426"
TOTP_SECRET = "7LYPYV53AB3BHDBP3TW7QTUZTY"  
SECRET_KEY = "5e5a8e32-602e-4ade-bb23-c6dbd32ebdd4"
INITIAL_CAPITAL = 100000.0  
CANDLE_INTERVAL = "FIVE_MINUTE" #
MARKET_OPEN = "09:15"
MARKET_CLOSE = "15:30"
EXCHANGE = "NSE" 
CANDLE_INTERVAL = "FIVE_MINUTE"
# WATCHLIST = {
#     "ADANIGREEN-EQ": "13966",
#     "RELIANCE-EQ": "2885"
# }
# WATCHLIST = {
#     "ADANIGREEN-EQ": "13966",
#     "RELIANCE-EQ": "2885",
#     "HDFCBANK-EQ": "1333",
#     "INFY-EQ": "1594",
#     "TCS-EQ": "11536",
#     "ONGC-EQ": "2475",
#     "GOLDBEES-EQ": "14507",
#     "OLAELEC-EQ": "21727",
#     "POWERGRID-EQ": "14977"
# }
# angel_macd_bot/config.py

# WATCHLIST = {
#     # Original Stocks
#     "ADANIGREEN-EQ": "13966",
#     "RELIANCE-EQ": "2885",
#     "HDFCBANK-EQ": "1333",
#     "INFY-EQ": "1594",
#     "TCS-EQ": "11536",
#     "ONGC-EQ": "2475",
#     "OLAELEC-EQ": "21727",
#     "POWERGRID-EQ": "14977",

#     # New Additions
#     "ADANIENT-EQ": "25",
#     "LEMONTREE-EQ": "21342",
#     "RVNL-EQ": "10440",
#     "CENTUM-EQ": "601",
#     "IRFC-EQ": "16030",
#     "DCW-EQ": "583",
#     "PAYTM-EQ": "4257",
#     "KALYANKJIL-EQ": "2362",
#     "NBCC-EQ": "12127",
#     "MIDHANI-EQ": "10565",
#     "HFCL-EQ": "254"
# }
WATCHLIST = {
    # ENERGY & RELIANCE
    "ADANIGREEN-EQ": "13966",
    "RELIANCE-EQ": "2885",
    "ONGC-EQ": "2475",
    "BPCL-EQ": "1350",
    
    # BANKING (Most stable data)
    "HDFCBANK-EQ": "1333",
    "ICICIBANK-EQ": "4963",
    "SBIN-EQ": "3045",
    "AXISBANK-EQ": "5900",
    "KOTAKBANK-EQ": "492",
    
    # IT (High momentum for MACD)
    "TCS-EQ": "11536",
    "INFY-EQ": "1594",
    "HCLTECH-EQ": "7229",
    "WIPRO-EQ": "3787",
    
    # CONSUMER & AUTO
    "ITC-EQ": "1660",
    "HINDUNILVR-EQ": "1394",
    "TATAMOTORS-EQ": "3456",
    "M&M-EQ": "2031",
    "TITAN-EQ": "3508",
    
    # PHARMA & METALS
    "TORNTPHARM-EQ": "11233",  # Your previous winner
    "SUNPHARMA-EQ": "3351",
    "TATASTEEL-EQ": "3499",
    "HINDALCO-EQ": "1363"
}
# config.py

# WATCHLIST = {
#     "RELIANCE-EQ": "2885",
#     "TCS-EQ": "11536",
#     "HDFCBANK-EQ": "1440",
#     "INFY-EQ": "1594",
#     "ICICIBANK-EQ": "16675",
#     "HINDUNILVR-EQ": "1394",
#     "ITC-EQ": "1660",
#     "SBIN-EQ": "3045",
#     "BHARTIARTL-EQ": "2714",
#     "KOTAKBANK-EQ": "492",
#     "LT-EQ": "11483",
#     "WIPRO-EQ": "3787",
#     "AXISBANK-EQ": "5900",
#     "TITAN-EQ": "3508",
#     "MARUTI-EQ": "6820",
#     "SUNPHARMA-EQ": "3351",
#     "BAJFINANCE-EQ": "317",
#     "HCLTECH-EQ": "7229",
#     "ONGC-EQ": "2475",
#     "NTPC-EQ": "407",
#     "POWERGRID-EQ": "14977", # Updated Token for Powergrid
#     "TATAMOTORS-EQ": "3456",
#     "TATASTEEL-EQ": "3499",
#     "JSWSTEEL-EQ": "11723",
#     "TECHM-EQ": "13036",
#     "INDUSINDBK-EQ": "5258",
#     "NESTLEIND-EQ": "1797",
#     "ULTRACEMCO-EQ": "11543",
#     "ADANIPORTS-EQ": "6385",
#     "DIVISLAB-EQ": "10940",
#     "DRREDDY-EQ": "107",
#     "BRITANNIA-EQ": "1161",
#     "EICHERMOT-EQ": "1220",
#     "COALINDIA-EQ": "2037",
#     "BPCL-EQ": "1350",
#     "IOC-EQ": "5948",
#     "HINDALCO-EQ": "1363",
#     "SBILIFE-EQ": "21924",
#     "BAJAJFINSV-EQ": "11331",
#     "TATACONSUM-EQ": "3432",
#     "HDFCLIFE-EQ": "467",
#     "M&M-EQ": "2031",
#     "HEROMOTOCO-EQ": "12809",
#     "UPL-EQ": "11287", #---
#     "DABUR-EQ": "11293",
#     "HAVELLS-EQ": "8387",
#     "ICICIPRULI-EQ": "1301",
#     "PAGEIND-EQ": "10618",
#     "BERGEPAINT-EQ": "252",
#     "TORNTPHARM-EQ": "11233",
#     "SIEMENS-EQ": "3088",
#     "AMBUJACEM-EQ": "1615",
#     "PIDILITIND-EQ": "1886",
#     "ADANIGREEN-EQ": "13966",
#     "ADANIENT-EQ": "1607",
#     "PAYTM-EQ": "22601",
#     "RVNL-EQ": "22743",
#     "IRFC-EQ": "22777",
#     "LEMONTREE-EQ": "18261",
#     "DCW-EQ": "6141"
# }

# STRATEGY_PARAMS = {
#     'fast_len': 12,
#     'slow_len': 26,
#     'signal_len': 9,
#     'trend_ema_len': 100,
#     'atr_len': 14,
#     'atr_mult': 2.5,
#     'peak_lookback': 5,
#     'risk_per_trade': 2.0,  # 2% per trade
#     'max_positions': 3,
# }
INITIAL_CAPITAL = 100000.0

STRATEGY_PARAMS = {
    'fast_len': 12,
    'slow_len': 26,
    'signal_len': 9,
    'trend_ema': 50,
    'trend_strength_threshold': 0.5,
    'min_volume_ratio': 1.2,
    'rsi_oversold': 40,
    'rsi_overbought': 70,
    'initial_stop_atr': 1.5,
    'trailing_stop_atr': 2.0,
    'trail_activation_pct': 0.8,
    'target_profit_pct': 2.5,
    'max_hold_candles': 48,
    'risk_per_trade': 1.0,  # 1% risk per trade
    'max_positions': 3,     # Max 3 stocks at a time
}