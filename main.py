# # # angel_macd_bot/main.py

# # import time
# # from datetime import datetime
# # import config
# # from smart_auth import get_session
# # from trader.data import get_candles
# # from trader.strategy import check_signals
# # from trader.logger import init_log, log_trade

# # def main():
# #     # 1. Initialize Log and Start Capital
# #     init_log()
# #     current_balance = config.INITIAL_CAPITAL
# #     active_trades = {} # Stores open paper positions: {symbol: entry_price}

# #     print(f"Bot Started. Initial Capital: {current_balance} INR")
    
# #     # 2. Login
# #     session = get_session()
# #     if not session: return

# #     while True:
# #         now = datetime.now().time()
        
# #         # --- MARKET HOURS CHECK ---
# #         # Only run between 09:15 and 15:30
# #         if now.strftime("%H:%M") < config.MARKET_OPEN:
# #             print("Waiting for market to open...")
# #             time.sleep(60)
# #             continue
            
# #         if now.strftime("%H:%M") >= config.MARKET_CLOSE:
# #             print("Market closed. Shutting down.")
# #             break

# #         # --- INTRADAY LOOP ---
# #         for symbol, token in config.WATCHLIST.items():
# #             print(f"Checking {symbol}...")
            
# #             # Fetch Data (Phase 1)
# #             df = get_candles(session, token)
# #             if df is None or len(df) < 50: continue

# #             # Check Signal (Phase 2)
# #             signal, price, sl = check_signals(df)
            
# #             # --- HEARTBEAT ---
# #             ltp = df.iloc[-1]['close']
# #             print(f"[{datetime.now().strftime('%H:%M:%S')}] {symbol} LTP: {ltp}")
            
# #             # --- PAPER TRADING LOGIC ---
            
# #             # 1. AUTO-SQUARE OFF (3:15 PM)
# #             if now.strftime("%H:%M") == "15:15" and symbol in active_trades:
# #                 entry_price = active_trades.pop(symbol)
# #                 pl = price - entry_price
# #                 current_balance += pl
# #                 log_trade(symbol, "SQUARE_OFF_EOD", price, current_balance, pl=pl)

# #             # 2. STOP LOSS CHECK
# #             elif symbol in active_trades:
# #                 # We'd ideally track the SL price set during the BUY signal
# #                 # For this simplified log, we'll check if signal is SELL
# #                 if signal == "SELL":
# #                     entry_price = active_trades.pop(symbol)
# #                     pl = price - entry_price
# #                     current_balance += pl
# #                     log_trade(symbol, "SELL", price, current_balance, pl=pl)

# #             # 3. NEW BUY SIGNAL
# #             elif signal == "BUY" and symbol not in active_trades:
# #                 if current_balance >= price: # Simple check if we have enough cash
# #                     active_trades[symbol] = price
# #                     log_trade(symbol, "BUY", price, current_balance, sl=sl)

# #             # To avoid API rate limits, sleep for 1 second between stocks
# #             time.sleep(1)

# #         # Wait for the next 5-minute candle (300 seconds)
# #         print("Sleeping until next candle...")
# #         time.sleep(300)

# # if __name__ == "__main__":
# #     main()





# # angel_macd_bot/main.py

# import time
# from datetime import datetime
# import config
# from smart_auth import get_session
# from trader.data import get_candles
# from trader.strategy import MACDStrategy
# from trader.logger import init_log, log_trade

# # def main():
# #     # 1. Initialize Log and Strategy
# #     init_log()
# #     strategy = MACDStrategy()
# #     current_balance = config.INITIAL_CAPITAL
    
# #     print(f"Bot Started. Initial Capital: {current_balance} INR")
# #     print(f"Strategy: MACD Peak Exit with {strategy.risk_per_trade}% risk per trade")
    
# #     # 2. Login
# #     session = get_session()\
# # angel_macd_bot/main.py

# def main():
#     # 1. Initialize Log and Strategy
#     init_log()
#     strategy = MACDStrategy()
#     current_balance = config.INITIAL_CAPITAL
    
#     print(f"Bot Started. Initial Capital: {current_balance} INR")
    
#     # Safe printing of strategy details
#     risk = getattr(strategy, 'risk_per_trade', 'N/A')
#     print(f"Strategy: MACD Balanced Setup with {risk}% risk per trade")
    
#     # 2. Login
#     session = get_session()
#     # ... (rest of the code) ...
#     if not session: 
#         print("Login failed. Exiting.")
#         return

#     while True:
#         now = datetime.now()
#         current_time = now.time()
        
#         # --- MARKET HOURS CHECK ---
#         if current_time.strftime("%H:%M") < config.MARKET_OPEN:
#             print(f"Waiting for market to open... Current time: {current_time}")
#             time.sleep(60)
#             continue
            
#         if current_time.strftime("%H:%M") >= config.MARKET_CLOSE:
#             print("Market closed. Squaring off positions and shutting down.")
            
#             # Square off all positions at market close
#             current_prices = {}
#             for symbol, token in config.WATCHLIST.items():
#                 df = get_candles(session, token)
#                 if df is not None and len(df) > 0:
#                     current_prices[symbol] = df.iloc[-1]['close']
            
#             exit_prices = strategy.square_off_all(current_prices)
            
#             # Log and update balance for squared off positions
#             for symbol, exit_price in exit_prices.items():
#                 # In real trading, you'd fetch actual entry price from broker
#                 # For paper trading, we'll estimate
#                 pl = 0  # Simplified - in real scenario track this properly
#                 current_balance += pl
#                 log_trade(symbol, "EOD_SQUAREOFF", exit_price, current_balance, pl=pl)
            
#             # Print summary
#             summary = strategy.get_position_summary()
#             print(f"Session Summary: {summary}")
#             break

#         # --- INTRADAY LOOP ---
#         print(f"\n--- Processing {len(config.WATCHLIST)} symbols at {now.strftime('%H:%M:%S')} ---")
        
#         for symbol, token in config.WATCHLIST.items():
#             try:
#                 print(f"Checking {symbol}...")
                
#                 # Fetch Data
#                 df = get_candles(session, token)
#                 if df is None or len(df) < 100:  # Need enough data for indicators
#                     print(f"  Insufficient data for {symbol}")
#                     continue

#                 # Check Signal using strategy
#                 signal, price, sl = strategy.check_signals(df, symbol)
                
#                 # --- HEARTBEAT ---
#                 ltp = df.iloc[-1]['close']
#                 print(f"  [{datetime.now().strftime('%H:%M:%S')}] {symbol} LTP: {ltp:.2f}")
                
#                 # --- PAPER TRADING LOGIC ---
#                 # 1. AUTO-SQUARE OFF (3:15 PM)
#                 if current_time.strftime("%H:%M") == "15:15" and symbol in strategy.active_positions:
#                     position = strategy.active_positions[symbol]
#                     pl = price - position['entry_price']
#                     current_balance += pl
#                     log_trade(symbol, "SQUARE_OFF_EOD", price, current_balance, pl=pl)
#                     # Position will be removed by strategy in check_signals
                
#                 # 2. Process new signals
#                 elif signal == "BUY":
#                     if current_balance >= price:  # Simple cash check
#                         # Note: Strategy already recorded the position internally
#                         log_trade(symbol, "BUY", price, current_balance, sl=sl)
#                         print(f"  BUY signal for {symbol} at {price:.2f}, SL: {sl:.2f}")
                
#                 elif signal == "SELL":
#                     # Find the position to calculate P&L
#                     if symbol in strategy.active_positions:
#                         position = strategy.active_positions[symbol]
#                         pl = price - position['entry_price']
#                         current_balance += pl
#                         log_trade(symbol, signal, price, current_balance, pl=pl)
#                         print(f"  {signal} signal for {symbol} at {price:.2f}, P&L: {pl:.2f}")
                
#                 # Rate limiting
#                 time.sleep(0.5)
                
#             except Exception as e:
#                 print(f"Error processing {symbol}: {e}")
#                 continue
        
#         # Wait for the next candle based on interval
#         if config.CANDLE_INTERVAL == "FIVE_MINUTE":
#             sleep_time = 300  # 5 minutes
#         elif config.CANDLE_INTERVAL == "ONE_MINUTE":
#             sleep_time = 60   # 1 minute
#         elif config.CANDLE_INTERVAL == "TEN_MINUTE":
#             sleep_time = 600  # 10 minutes
#         else:
#             sleep_time = 300  # Default 5 minutes
        
#         # Adjust sleep to align with candle boundaries
#         seconds_past_minute = now.second
#         if config.CANDLE_INTERVAL == "FIVE_MINUTE":
#             minutes_past_five = now.minute % 5
#             extra_sleep = (5 - minutes_past_five) * 60 - seconds_past_minute
#         else:
#             extra_sleep = 60 - seconds_past_minute
        
#         sleep_time = max(10, extra_sleep)  # Minimum 10 seconds
        
#         print(f"\nSleeping for {sleep_time} seconds until next candle...")
#         time.sleep(sleep_time)

# if __name__ == "__main__":
#     main()






# angel_macd_bot/main.py

import time
from datetime import datetime
import config
from smart_auth import get_session
from trader.data import get_candles
from trader.strategy import MACDStrategy
from trader.logger import init_log, log_trade
from trader.logger import setup_realtime_log
def main():
    
    # 1. Initialize Log and Strategy
    init_log()
    strategy = MACDStrategy()
    current_balance = config.INITIAL_CAPITAL
    setup_realtime_log(mode="live")
    
    print("="*50)
    print(f"ANGEL ONE MACD BOT - STARTED")
    print(f"Start Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Initial Capital: {current_balance} INR")
    
    # Safe printing of strategy details to avoid AttributeError
    risk = getattr(strategy, 'risk_per_trade', '2.0') 
    print(f"Strategy: MACD Balanced Setup ({risk}% Risk/Trade)")
    print("="*50)
    
    # 2. Login to Angel One
    session = get_session()
    if not session: 
        print("CRITICAL: Login failed. Please check your credentials and TOTP.")
        return

    print("System Online. Entering Market Watch Mode...")

    while True:
        now = datetime.now()
        current_time_str = now.strftime("%H:%M")
        
        # --- MARKET HOURS CHECK ---
        # 1. Wait if market hasn't opened yet
        if current_time_str < config.MARKET_OPEN:
            print(f"[{now.strftime('%H:%M:%S')}] Waiting for market to open at {config.MARKET_OPEN}...")
            time.sleep(60)
            continue
            
        # 2. Shut down if market is closed
        if current_time_str >= config.MARKET_CLOSE:
            print("="*50)
            print("MARKET CLOSED. Performing End-of-Day cleanup...")
            # Optional: Add logic here to summarize today's performance
            print("Shutting down bot. See you tomorrow!")
            break

        # --- INTRADAY TRADING LOOP ---
        print(f"\n--- Scanning Watchlist: {len(config.WATCHLIST)} Stocks at {now.strftime('%H:%M:%S')} ---")
        
        for symbol, token in config.WATCHLIST.items():
            try:
                # A. Fetch Data (data.py handles the 5-min rounding and retries)
                print(f"Checking {symbol}...", end=" ", flush=True)
                df = get_candles(session, token)
                
                if df is None or len(df) < 50:
                    print(f"Insufficient Data.")
                    continue

                # B. Check Strategy Signals
                # Returns: (signal, price, stop_loss)
                result = strategy.check_signals(df, symbol)
                
                # Handle inconsistent return lengths from strategy.py
                if len(result) == 3:
                    signal, price, sl = result
                else:
                    signal, price = result
                    sl = None

                # C. Heartbeat / LTP Print
                ltp = df.iloc[-1]['close']
                print(f"LTP: {ltp:.2f} | Signal: {signal}")

                # D. Paper Trading Execution Logic
                
                # 1. AUTO-SQUARE OFF (Safety at 15:15)
                if current_time_str == "15:15" and symbol in strategy.active_positions:
                    pos = strategy.active_positions[symbol]
                    pl = price - pos['entry_price']
                    current_balance += pl
                    log_trade(symbol, "SQUARE_OFF_EOD", price, current_balance, pl=pl)
                    print(f" >>> EOD SQUARE OFF: {symbol} at {price} | P&L: {pl:.2f}")

                # 2. NEW BUY SIGNAL
                elif signal == "BUY":
                    # strategy.py already added this to active_positions internally
                    log_trade(symbol, "BUY", price, current_balance, sl=sl)
                    print(f" >>> [ENTRY] BUY {symbol} at {price:.2f} | SL: {sl:.2f}")

                # 3. SELL / EXIT SIGNAL
                elif signal == "SELL":
                    # We look for the trade in position_history to get P&L
                    if strategy.position_history:
                        last_trade = strategy.position_history[-1]
                        if last_trade['symbol'] == symbol:
                            pl = last_trade['pnl']
                            current_balance += pl
                            log_trade(symbol, "SELL", price, current_balance, pl=pl)
                            print(f" >>> [EXIT] SOLD {symbol} at {price:.2f} | P&L: {pl:.2f}")

                # --- RATE LIMIT PROTECTION ---
                # Sleep for 2 seconds between each stock to avoid AB1004 errors
                time.sleep(2.0)

            except Exception as e:
                print(f"Error processing {symbol}: {e}")
                time.sleep(1)
        
        # E. Sync with the next 5-minute candle
        # This prevents the bot from spamming the same candle repeatedly
        print(f"\nScan complete. Sleeping until the next candle boundary...")
        time.sleep(120) # 2-minute sleep before restarting the loop

if __name__ == "__main__":
    main()