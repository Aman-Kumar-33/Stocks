# # # angel_macd_bot/trader/data.py

# # import pandas as pd
# # from datetime import datetime, timedelta
# # import config

# # def get_candles(session, symbol_token):
# #     """Fetches historical candle data from Angel One."""
# #     try:
# #         # Define time range (fetching last 5 days to ensure EMA/MACD stability)
# #         to_date = datetime.now().strftime('%Y-%m-%d %H:%M')
# #         from_date = (datetime.now() - timedelta(days=5)).strftime('%Y-%m-%d %H:%M')
        
# #         params = {
# #             "exchange": config.EXCHANGE,
# #             "symboltoken": symbol_token,
# #             "interval": config.CANDLE_INTERVAL,
# #             "fromdate": from_date,
# #             "todate": to_date
# #         }
        
# #         response = session.getCandleData(params)
        
# #         if response['status'] and response['data']:
# #             # Convert raw list to a clean DataFrame
# #             columns = ['timestamp', 'open', 'high', 'low', 'close', 'volume']
# #             df = pd.DataFrame(response['data'], columns=columns)
            
# #             # Convert numeric columns to float
# #             for col in ['open', 'high', 'low', 'close', 'volume']:
# #                 df[col] = pd.to_numeric(df[col])
                
# #             return df
# #         else:
# #             print(f"Data Error: {response.get('message')}")
# #             return None
            
# #     except Exception as e:
# #         print(f"Failed to fetch data for {symbol_token}: {e}")
# #         return None




# # angel_macd_bot/trader/data.py

# import pandas as pd
# from datetime import datetime, timedelta
# import config

# def get_candles(session, symbol_token):
#     """Fetches historical candle data from Angel One with corrected formatting."""
#     try:
#         # 1. Format dates strictly: YYYY-MM-DD HH:mm
#         # We subtract 2 minutes from 'now' to avoid requesting an incomplete candle
#         to_date_dt = datetime.now() - timedelta(minutes=2)
#         to_date = to_date_dt.strftime('%Y-%m-%d %H:%M')
        
#         # Pull 5 days of data to ensure indicators (like EMA 100) have enough history
#         from_date = (to_date_dt - timedelta(days=5)).strftime('%Y-%m-%d %H:%M')
        
#         params = {
#             "exchange": config.EXCHANGE,
#             "symboltoken": symbol_token,
#             "interval": config.CANDLE_INTERVAL,
#             "fromdate": from_date,
#             "todate": to_date
#         }
        
#         # 2. Make the request
#         response = session.getCandleData(params)
        
#         if response and response.get('status') and response.get('data'):
#             columns = ['timestamp', 'open', 'high', 'low', 'close', 'volume']
#             df = pd.DataFrame(response['data'], columns=columns)
            
#             # 3. Data type conversion
#             for col in ['open', 'high', 'low', 'close', 'volume']:
#                 df[col] = pd.to_numeric(df[col], errors='coerce')
            
#             # Convert timestamp string to datetime objects
#             df['timestamp'] = pd.to_datetime(df['timestamp'])
            
#             return df
            
#         else:
#             # This catches the AB1004 error without crashing
#             msg = response.get('message') if response else "Empty Response"
#             print(f"  [API Warning] {symbol_token}: {msg}")
#             return None
            
#     except Exception as e:
#         print(f"  [System Error] Data fetch failed for {symbol_token}: {e}")
#         return None




# angel_macd_bot/trader/data.py

import pandas as pd
from datetime import datetime, timedelta
import time
import config

def get_candles(session, symbol_token):
    """Fetches candles with time-alignment and automatic retry logic."""
    # Try up to 3 times before giving up
    for attempt in range(3):
        try:
            # 1. ALIGN TIME: API prefers clean 5-minute intervals
            now = datetime.now()
            # Round down to the last 5-minute candle (e.g., 10:23 -> 10:20)
            rounded_to = now - timedelta(minutes=now.minute % 5, seconds=now.second, microseconds=now.microsecond)
            
            # Use a conservative 10-minute buffer to ensure the candle is fully formed
            to_date_dt = rounded_to - timedelta(minutes=5)
            to_date = to_date_dt.strftime('%Y-%m-%d %H:%M')
            
            # Pull 15 days of data for a solid indicator warm-up
            from_date = (to_date_dt - timedelta(days=15)).strftime('%Y-%m-%d %H:%M')
            
            params = {
                "exchange": config.EXCHANGE,
                "symboltoken": symbol_token,
                "interval": config.CANDLE_INTERVAL,
                "fromdate": from_date,
                "todate": to_date
            }
            
            response = session.getCandleData(params)
            
            if response and response.get('status') and response.get('data'):
                columns = ['timestamp', 'open', 'high', 'low', 'close', 'volume']
                df = pd.DataFrame(response['data'], columns=columns)
                for col in ['open', 'high', 'low', 'close', 'volume']:
                    df[col] = pd.to_numeric(df[col], errors='coerce')
                return df
            
            # If we get here, the server responded with an error
            print(f"  [Attempt {attempt+1}] {symbol_token} busy. Retrying in 2s...")
            time.sleep(2)
            
        except Exception as e:
            print(f"  [Network Error] {e}. Retrying...")
            time.sleep(3)
            
    return None