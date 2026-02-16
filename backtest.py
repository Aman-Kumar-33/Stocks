# # # # # # # # # angel_macd_bot/backtest.py

# # # # # # # # from datetime import datetime, timedelta
# # # # # # # # import pandas as pd
# # # # # # # # import config
# # # # # # # # from smart_auth import get_session
# # # # # # # # from trader.strategy import MACDStrategy

# # # # # # # # def run_backtest(symbol, token, days=30):
# # # # # # # #     session = get_session()
# # # # # # # #     if not session: return

# # # # # # # #     print(f"--- Backtesting {symbol} for last {days} days ---")
    
# # # # # # # #     # 1. Fetch a large block of data
# # # # # # # #     to_date = datetime.now().strftime('%Y-%m-%d %H:%M')
# # # # # # # #     from_date = (datetime.now() - timedelta(days=days)).strftime('%Y-%m-%d %H:%M')
    
# # # # # # # #     params = {
# # # # # # # #         "exchange": config.EXCHANGE,
# # # # # # # #         "symboltoken": token,
# # # # # # # #         "interval": config.CANDLE_INTERVAL,
# # # # # # # #         "fromdate": from_date,
# # # # # # # #         "todate": to_date
# # # # # # # #     }
    
# # # # # # # #     response = session.getCandleData(params)
# # # # # # # #     if not response or not response.get('status'):
# # # # # # # #         print("Failed to fetch historical data.")
# # # # # # # #         return

# # # # # # # #     # 2. Prepare Data
# # # # # # # #     df = pd.DataFrame(response['data'], columns=['timestamp', 'open', 'high', 'low', 'close', 'volume'])
# # # # # # # #     for col in ['open', 'high', 'low', 'close', 'volume']:
# # # # # # # #         df[col] = pd.to_numeric(df[col])
    
# # # # # # # #     # 3. Simulation Loop
# # # # # # # #     strategy = MACDStrategy()
# # # # # # # #     initial_balance = 100000.0
# # # # # # # #     balance = initial_balance
    
# # # # # # # #     print(f"Starting Simulation with {balance} INR...")

# # # # # # # #     # We start from index 100 to allow indicators to warm up
# # # # # # # #     for i in range(100, len(df)):
# # # # # # # #         window = df.iloc[:i+1] # Feed the strategy data up to THIS point in time
# # # # # # # #         signal, price, sl = strategy.check_signals(window, symbol)
        
# # # # # # # #         if signal == "BUY":
# # # # # # # #             print(f"[{df.iloc[i]['timestamp']}] BUY at {price:.2f}")
# # # # # # # #         elif signal == "SELL":
# # # # # # # #             # Calculate P&L for the last trade in history
# # # # # # # #             last_trade = strategy.position_history[-1]
# # # # # # # #             pnl = last_trade['pnl']
# # # # # # # #             balance += pnl
# # # # # # # #             print(f"[{df.iloc[i]['timestamp']}] SELL at {price:.2f} | P&L: {pnl:.2f} | New Balance: {balance:.2f}")

# # # # # # # #     # 4. Final Report
# # # # # # # #     summary = strategy.get_position_summary()
# # # # # # # #     print("\n" + "="*30)
# # # # # # # #     print(f"BACKTEST RESULTS for {symbol}")
# # # # # # # #     print(f"Total Trades: {summary['total_trades']}")
# # # # # # # #     print(f"Win Rate: {summary.get('win_rate', 0):.2f}%")
# # # # # # # #     print(f"Final Balance: {balance:.2f} INR")
# # # # # # # #     print(f"Net Return: {((balance - initial_balance)/initial_balance)*100:.2f}%")
# # # # # # # #     print("="*30)

# # # # # # # # if __name__ == "__main__":
# # # # # # # #     # Test with one stock first
# # # # # # # #     run_backtest("ADANIGREEN-EQ", "13966", days=15)


# # # # # # # # angel_macd_bot/backtest.py

# # # # # # # from datetime import datetime, timedelta
# # # # # # # import pandas as pd
# # # # # # # import config
# # # # # # # from smart_auth import get_session
# # # # # # # from trader.strategy import MACDStrategy

# # # # # # # def run_backtest(symbol, token, days=15):
# # # # # # #     session = get_session()
# # # # # # #     if not session: return

# # # # # # #     print(f"--- Backtesting {symbol} for last {days} days ---")
    
# # # # # # #     # 1. Fetch historical data
# # # # # # #     to_date = datetime.now().strftime('%Y-%m-%d %H:%M')
# # # # # # #     from_date = (datetime.now() - timedelta(days=days)).strftime('%Y-%m-%d %H:%M')
    
# # # # # # #     params = {
# # # # # # #         "exchange": config.EXCHANGE,
# # # # # # #         "symboltoken": token,
# # # # # # #         "interval": config.CANDLE_INTERVAL,
# # # # # # #         "fromdate": from_date,
# # # # # # #         "todate": to_date
# # # # # # #     }
    
# # # # # # #     response = session.getCandleData(params)
# # # # # # #     if not response or not response.get('status'):
# # # # # # #         print("Failed to fetch historical data.")
# # # # # # #         return

# # # # # # #     # 2. Prepare Data
# # # # # # #     df = pd.DataFrame(response['data'], columns=['timestamp', 'open', 'high', 'low', 'close', 'volume'])
# # # # # # #     for col in ['open', 'high', 'low', 'close', 'volume']:
# # # # # # #         df[col] = pd.to_numeric(df[col])
    
# # # # # # #     # 3. Simulation Loop
# # # # # # #     strategy = MACDStrategy()
# # # # # # #     initial_balance = 100000.0
# # # # # # #     balance = initial_balance
    
# # # # # # #     print(f"Starting Simulation with {balance} INR...")

# # # # # # #     # Start after 100 rows to allow indicators to warm up
# # # # # # #     for i in range(100, len(df)):
# # # # # # #         window = df.iloc[:i+1] 
# # # # # # #         signal, price, sl = strategy.check_signals(window, symbol)
        
# # # # # # #         if signal == "BUY":
# # # # # # #             print(f"[{df.iloc[i]['timestamp']}] BUY at {price:.2f}")
# # # # # # #         elif signal == "SELL":
# # # # # # #             # Access the history directly since get_position_summary is a string
# # # # # # #             if strategy.position_history:
# # # # # # #                 last_trade = strategy.position_history[-1]
# # # # # # #                 pnl = last_trade['pnl']
# # # # # # #                 balance += pnl
# # # # # # #                 print(f"[{df.iloc[i]['timestamp']}] SELL at {price:.2f} | P&L: {pnl:.2f} | New Balance: {balance:.2f}")

# # # # # # #     # 4. Final Report (Fixed to calculate from position_history)
# # # # # # #     history = strategy.position_history
# # # # # # #     total_trades = len(history)
# # # # # # #     wins = sum(1 for t in history if t['pnl'] > 0)
# # # # # # #     win_rate = (wins / total_trades * 100) if total_trades > 0 else 0
    
# # # # # # #     print("\n" + "="*30)
# # # # # # #     print(f"BACKTEST RESULTS for {symbol}")
# # # # # # #     print(f"Total Trades: {total_trades}")
# # # # # # #     print(f"Win Rate: {win_rate:.2f}%")
# # # # # # #     print(f"Final Balance: {balance:.2f} INR")
# # # # # # #     print(f"Net Return: {((balance - initial_balance)/initial_balance)*100:.2f}%")
# # # # # # #     print("="*30)

# # # # # # # if __name__ == "__main__":
# # # # # # #     run_backtest("ADANIGREEN-EQ", "13966", days=15)




# # # # # # # angel_macd_bot/backtest.py

# # # # # # from datetime import datetime, timedelta
# # # # # # import pandas as pd
# # # # # # import time
# # # # # # import config
# # # # # # from smart_auth import get_session
# # # # # # from trader.strategy import MACDStrategy

# # # # # # def run_multi_backtest(watchlist, days=15):
# # # # # #     session = get_session()
# # # # # #     if not session: return

# # # # # #     results = []
# # # # # #     initial_balance = 100000.0

# # # # # #     print(f"--- Starting Multi-Stock Backtest for last {days} days ---")
    
# # # # # #     for symbol, token in watchlist.items():
# # # # # #         print(f"\nTesting {symbol}...")
        
# # # # # #         # 1. Fetch historical data
# # # # # #         to_date = datetime.now().strftime('%Y-%m-%d %H:%M')
# # # # # #         from_date = (datetime.now() - timedelta(days=days)).strftime('%Y-%m-%d %H:%M')
        
# # # # # #         params = {
# # # # # #             "exchange": config.EXCHANGE,
# # # # # #             "symboltoken": token,
# # # # # #             "interval": config.CANDLE_INTERVAL,
# # # # # #             "fromdate": from_date,
# # # # # #             "todate": to_date
# # # # # #         }
        
# # # # # #         try:
# # # # # #             response = session.getCandleData(params)
# # # # # #             if not response or not response.get('status') or not response.get('data'):
# # # # # #                 print(f"Skipping {symbol}: No data found.")
# # # # # #                 continue

# # # # # #             # 2. Prepare Data
# # # # # #             df = pd.DataFrame(response['data'], columns=['timestamp', 'open', 'high', 'low', 'close', 'volume'])
# # # # # #             for col in ['open', 'high', 'low', 'close', 'volume']:
# # # # # #                 df[col] = pd.to_numeric(df[col])
            
# # # # # #             # 3. Simulation
# # # # # #             strategy = MACDStrategy()
# # # # # #             balance = initial_balance
            
# # # # # #             for i in range(100, len(df)):
# # # # # #                 window = df.iloc[:i+1] 
                
# # # # # #                 # --- FIX: SAFE UNPACKING ---
# # # # # #                 # This handles both (signal, price, sl) AND (signal, price)
# # # # # #                 raw_out = strategy.check_signals(window, symbol)
                
# # # # # #                 if len(raw_out) == 3:
# # # # # #                     signal, price, sl = raw_out
# # # # # #                 else:
# # # # # #                     signal, price = raw_out
# # # # # #                     sl = None
                
# # # # # #                 if signal == "SELL" and strategy.position_history:
# # # # # #                     balance += strategy.position_history[-1]['pnl']

# # # # # #             # 4. Collect Stats
# # # # # #             history = strategy.position_history
# # # # # #             total_trades = len(history)
# # # # # #             wins = sum(1 for t in history if t['pnl'] > 0)
# # # # # #             win_rate = (wins / total_trades * 100) if total_trades > 0 else 0
# # # # # #             net_return = ((balance - initial_balance) / initial_balance) * 100
            
# # # # # #             results.append({
# # # # # #                 "Symbol": symbol,
# # # # # #                 "Trades": total_trades,
# # # # # #                 "WinRate": f"{win_rate:.1f}%",
# # # # # #                 "Return": f"{net_return:.2f}%",
# # # # # #                 "FinalBalance": round(balance, 2)
# # # # # #             })
            
# # # # # #             time.sleep(1)

# # # # # #         except Exception as e:
# # # # # #             print(f"Error testing {symbol}: {e}")

# # # # # #     # --- FINAL LEADERBOARD ---
# # # # # #     print("\n" + "="*50)
# # # # # #     print(f"{'SYMBOL':<15} | {'TRADES':<7} | {'WIN RATE':<10} | {'RETURN':<10}")
# # # # # #     print("-" * 50)
    
# # # # # #     sorted_results = sorted(results, key=lambda x: float(x['Return'].strip('%')), reverse=True)
    
# # # # # #     for res in sorted_results:
# # # # # #         print(f"{res['Symbol']:<15} | {res['Trades']:<7} | {res['WinRate']:<10} | {res['Return']:<10}")
# # # # # #     print("="*50)

# # # # # # if __name__ == "__main__":
# # # # # #     run_multi_backtest(config.WATCHLIST, days=15)





# # # # # # angel_macd_bot/backtest.py
# # # # # from datetime import datetime, timedelta
# # # # # import pandas as pd
# # # # # import time
# # # # # import config
# # # # # from smart_auth import get_session
# # # # # from trader.strategy import MACDStrategy

# # # # # def run_60_day_backtest(watchlist):
# # # # #     session = get_session()
# # # # #     if not session: return
    
# # # # #     results = []
# # # # #     days_to_test = 60 # BIGGER WINDOW
# # # # #     print(f"--- Starting 60-Day Backtest ---")

# # # # #     for symbol, token in watchlist.items():
# # # # #         print(f"Testing {symbol}...", end=" ", flush=True)
# # # # #         to_date = datetime.now().strftime('%Y-%m-%d %H:%M')
# # # # #         from_date = (datetime.now() - timedelta(days=days_to_test)).strftime('%Y-%m-%d %H:%M')
        
# # # # #         params = {"exchange": config.EXCHANGE, "symboltoken": token, "interval": config.CANDLE_INTERVAL, "fromdate": from_date, "todate": to_date}
        
# # # # #         try:
# # # # #             response = session.getCandleData(params)
# # # # #             if not response or not response.get('data'):
# # # # #                 print("No data.")
# # # # #                 continue

# # # # #             df = pd.DataFrame(response['data'], columns=['timestamp', 'open', 'high', 'low', 'close', 'volume'])
# # # # #             for col in ['open', 'high', 'low', 'close', 'volume']:
# # # # #                 df[col] = pd.to_numeric(df[col])
            
# # # # #             strategy = MACDStrategy()
# # # # #             balance = 100000.0
            
# # # # #             for i in range(60, len(df)):
# # # # #                 res = strategy.check_signals(df.iloc[:i+1], symbol)
# # # # #                 if res[0] == "SELL":
# # # # #                     balance += strategy.position_history[-1]['pnl']

# # # # #             history = strategy.position_history
# # # # #             trades = len(history)
# # # # #             wins = sum(1 for t in history if t['pnl'] > 0)
# # # # #             win_rate = (wins / trades * 100) if trades > 0 else 0
# # # # #             ret = ((balance - 100000.0) / 100000.0) * 100
            
# # # # #             results.append({"Symbol": symbol, "Trades": trades, "WinRate": f"{win_rate:.1f}%", "Return": f"{ret:.2f}%"})
# # # # #             print(f"Done. ({trades} trades)")
# # # # #             time.sleep(1)
# # # # #         except Exception as e:
# # # # #             print(f"Error: {e}")

# # # # #     print("\n" + "="*50 + "\nLEADERBOARD (60 DAYS)\n" + "="*50)
# # # # #     for r in sorted(results, key=lambda x: float(x['Return'].strip('%')), reverse=True):
# # # # #         print(f"{r['Symbol']:<15} | Trades: {r['Trades']:<4} | WR: {r['WinRate']:<7} | Return: {r['Return']}")
    
# # # # # if __name__ == "__main__":
# # # # #     run_60_day_backtest(config.WATCHLIST)





# # # # # angel_macd_bot/backtest.py

# # # # import pandas as pd
# # # # import time
# # # # from datetime import datetime, timedelta
# # # # import config
# # # # from smart_auth import get_session
# # # # from trader.strategy import MACDStrategy
# # # # from trader.logger import setup_realtime_log
# # # # import urllib3
# # # # urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
# # # # def run_professional_backtest(watchlist, days_to_test=60):
# # # #     setup_realtime_log(mode="backtest")
# # # #     session = get_session()
# # # #     if not session:
# # # #         print("Failed to start session. Check credentials.")
# # # #         return
    
# # # #     overall_results = []
# # # #     grand_total_pnl = 0.0
    
# # # #     print("="*70)
# # # #     print(f"🚀 STARTING PROFESSIONAL BACKTEST ({days_to_test} DAYS)")
# # # #     print(f"Initial Capital: {config.INITIAL_CAPITAL} INR")
# # # #     print("="*70)

# # # #     for symbol, token in watchlist.items():
# # # #         print(f"\n🔍 Analyzing {symbol}...", end="\n", flush=True)
        
# # # #         # 1. Fetch Historical Data
# # # #         to_date = datetime.now().strftime('%Y-%m-%d %H:%M')
# # # #         from_date = (datetime.now() - timedelta(days=days_to_test)).strftime('%Y-%m-%d %H:%M')
        
# # # #         params = {
# # # #             "exchange": config.EXCHANGE,
# # # #             "symboltoken": token,
# # # #             "interval": config.CANDLE_INTERVAL,
# # # #             "fromdate": from_date,
# # # #             "todate": to_date
# # # #         }
        
# # # #         try:
# # # #             response = session.getCandleData(params)
# # # #             if not response or not response.get('status') or not response.get('data'):
# # # #                 print(f"   ⚠️ No data found for {symbol}. Skipping.")
# # # #                 continue

# # # #             # 2. Prepare Data
# # # #             df = pd.DataFrame(response['data'], columns=['timestamp', 'open', 'high', 'low', 'close', 'volume'])
# # # #             for col in ['open', 'high', 'low', 'close', 'volume']:
# # # #                 df[col] = pd.to_numeric(df[col])
            
# # # #             # 3. Initialize Strategy for this stock
# # # #             # We pass config so it picks up your STRATEGY_PARAMS
# # # #             strategy = MACDStrategy(config={'strategy_params': config.STRATEGY_PARAMS})
            
# # # #             # 4. Simulation Loop (Candle by Candle)
# # # #             # Start at index 60 to allow indicators to warm up
# # # #             for i in range(60, len(df)):
# # # #                 current_window = df.iloc[:i+1]
                
# # # #                 # Check for Signal
# # # #                 res = strategy.check_signals(current_window, symbol)
                
# # # #                 # Signal Unpacking
# # # #                 signal = res[0]
# # # #                 price = res[1]
                
# # # #                 # Logic to handle the "SELL" and P&L printing happens inside strategy.py
# # # #                 # This script just facilitates the data flow.

# # # #             # 5. Collect Statistics for this stock
# # # #             summary_str = strategy.get_position_summary()
            
# # # #             # Extract Net PnL from history for the leaderboard
# # # #             stock_pnl = sum(t['pnl_money'] for t in strategy.position_history)
# # # #             grand_total_pnl += stock_pnl
            
# # # #             overall_results.append({
# # # #                 "Symbol": symbol,
# # # #                 "Trades": len(strategy.position_history),
# # # #                 "PnL": round(stock_pnl, 2),
# # # #                 "Summary": summary_str
# # # #             })
            
# # # #             # Respect API limits during backtest
# # # #             time.sleep(1.2)

# # # #         except Exception as e:
# # # #             print(f"   ❌ Error testing {symbol}: {e}")

# # # #     # --- FINAL PERFORMANCE LEADERBOARD ---
# # # #     print("\n" + "="*80)
# # # #     print(f"🏆 FINAL PERFORMANCE LEADERBOARD (LAST {days_to_test} DAYS)")
# # # #     print("="*80)
# # # #     print(f"{'SYMBOL':<15} | {'TRADES':<8} | {'NET P&L (INR)':<15} | {'OVERALL STATUS'}")
# # # #     print("-" * 80)
    
# # # #     # Sort results by Profit
# # # #     sorted_results = sorted(overall_results, key=lambda x: x['PnL'], reverse=True)
    
# # # #     for res in sorted_results:
# # # #         status = "🟢 PROFIT" if res['PnL'] > 0 else "🔴 LOSS"
# # # #         print(f"{res['Symbol']:<15} | {res['Trades']:<8} | {res['PnL']:<15} | {status}")
        
# # # #     print("-" * 80)
# # # #     print(f"GRAND TOTAL PORTFOLIO P&L: {grand_total_pnl:.2f} INR")
# # # #     final_cap = config.INITIAL_CAPITAL + grand_total_pnl
# # # #     print(f"FINAL PORTFOLIO VALUE: {final_cap:.2f} INR")
# # # #     print("="*80)

# # # # if __name__ == "__main__":
# # # #     # Ensure your config.py has INITIAL_CAPITAL = 100000.0
# # # #     run_professional_backtest(config.WATCHLIST, days_to_test=60)







# # # # angel_macd_bot/backtest.py

# # # import pandas as pd
# # # import time
# # # import sys
# # # import urllib3
# # # from datetime import datetime, timedelta
# # # import config
# # # from smart_auth import get_session
# # # from trader.strategy import MACDStrategy
# # # from trader.logger import setup_realtime_log

# # # # 1. SSL BYPASS: Disables certificate verification for local network/antivirus interference
# # # urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# # # def run_professional_backtest(watchlist, days_to_test=60):
# # #     # Setup dual logging (Terminal + .txt file)
# # #     setup_realtime_log(mode="backtest")
    
# # #     session = get_session()
# # #     if not session:
# # #         print("❌ Failed to start session. Check credentials.")
# # #         return
    
# # #     # Force Disable SSL on the session object
# # #     session.verify = False 
    
# # #     overall_results = []
    
# # #     print("="*70)
# # #     print(f"🚀 STARTING PRODUCTION-GRADE BACKTEST ({days_to_test} DAYS)")
# # #     print(f"Initial Capital: ₹{config.INITIAL_CAPITAL}")
# # #     print("="*70)

# # #     for symbol, token in watchlist.items():
# # #         print(f"\n🔍 Analyzing {symbol}...")
        
# # #         # Determine timeframe window
# # #         to_date = datetime.now().strftime('%Y-%m-%d %H:%M')
# # #         from_date = (datetime.now() - timedelta(days=days_to_test)).strftime('%Y-%m-%d %H:%M')
        
# # #         params = {
# # #             "exchange": config.EXCHANGE,
# # #             "symboltoken": token,
# # #             "interval": config.CANDLE_INTERVAL,
# # #             "fromdate": from_date,
# # #             "todate": to_date
# # #         }
        
# # #         # 2. ROBUST RETRY LOGIC: Handles AB1004 (Server Busy) and Network Drops
# # #         df = None
# # #         for attempt in range(3):
# # #             try:
# # #                 # Add a mandatory sleep to stay under rate limits
# # #                 time.sleep(2.5) 
                
# # #                 response = session.getCandleData(params)
                
# # #                 if response and response.get('status') and response.get('data'):
# # #                     df = pd.DataFrame(response['data'], columns=['timestamp', 'open', 'high', 'low', 'close', 'volume'])
# # #                     for col in ['open', 'high', 'low', 'close', 'volume']:
# # #                         df[col] = pd.to_numeric(df[col])
# # #                     break # Success, exit retry loop
# # #                 else:
# # #                     msg = response.get('message', 'Unknown Error')
# # #                     print(f"   ⏳ Attempt {attempt+1} failed: {msg}. Retrying in 5s...")
# # #                     time.sleep(5)
# # #             except Exception as e:
# # #                 print(f"   ❌ Attempt {attempt+1} network error: {e}")
# # #                 time.sleep(5)

# # #         if df is None:
# # #             print(f"   ⚠️ Skipping {symbol}: No data returned after 3 attempts.")
# # #             continue

# # #         # 3. RUN SIMULATION
# # #         try:
# # #             strategy = MACDStrategy(config={'strategy_params': config.STRATEGY_PARAMS})
            
# # #             # Simulated time-walk
# # #             for i in range(100, len(df)):
# # #                 current_window = df.iloc[:i+1]
# # #                 strategy.check_signals(current_window, symbol)

# # #             # 4. CAPTURE DATA FOR LEADERBOARD
# # #             # Using the corrected P&L tracking from strategy.py
# # #             total_trades = len(strategy.position_history)
# # #             net_pnl = strategy.current_capital - strategy.initial_capital
# # #             pf = strategy.calculate_profit_factor()
            
# # #             overall_results.append({
# # #                 "Symbol": symbol,
# # #                 "Trades": total_trades,
# # #                 "PnL": round(net_pnl, 2),
# # #                 "PF": pf
# # #             })
            
# # #         except Exception as e:
# # #             print(f"   ❌ Error during simulation for {symbol}: {e}")

# # #     # --- FINAL SUMMARY LEADERBOARD ---
# # #     print("\n" + "="*80)
# # #     print(f"🏆 PERFORMANCE LEADERBOARD (LAST {days_to_test} DAYS)")
# # #     print("="*80)
# # #     print(f"{'SYMBOL':<15} | {'TRADES':<8} | {'NET P&L (INR)':<15} | {'PROFIT FACTOR'}")
# # #     print("-" * 80)
    
# # #     sorted_results = sorted(overall_results, key=lambda x: x['PnL'], reverse=True)
    
# # #     total_system_pnl = 0
# # #     for res in sorted_results:
# # #         total_system_pnl += res['PnL']
# # #         pf_str = f"{res['PF']:.2f}" if res['PF'] != float('inf') else "∞"
# # #         print(f"{res['Symbol']:<15} | {res['Trades']:<8} | {res['PnL']:<15.2f} | {pf_str}")
        
# # #     print("-" * 80)
# # #     print(f"GRAND TOTAL PORTFOLIO P&L: ₹{total_system_pnl:.2f}")
# # #     print(f"FINAL PORTFOLIO VALUE: ₹{config.INITIAL_CAPITAL + total_system_pnl:.2f}")
# # #     print("="*80)

# # # if __name__ == "__main__":
# # #     run_professional_backtest(config.WATCHLIST, days_to_test=60)







# # # angel_macd_bot/backtest.py
# # import urllib3
# # import os

# # # --- THIS MUST BE AT THE VERY TOP ---
# # urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
# # os.environ['CURL_CA_BUNDLE'] = ''
# # import pandas as pd
# # import time
# # import sys
# # import urllib3
# # from datetime import datetime, timedelta
# # import config
# # from smart_auth import get_session
# # from trader.strategy import MACDStrategy
# # from trader.logger import setup_realtime_log


# # def run_professional_backtest(watchlist, days_to_test=60):
# #     # START LOGGING: Everything printed below goes to terminal AND .txt
# #     setup_realtime_log(mode="backtest")
    
# #     session = get_session()
# #     if not session:
# #         print("❌ Failed to start session. Check credentials.")
# #         return
    
# #     # Force SSL bypass on the session
# #     session.verify = False 
    
# #     overall_results = []
    
# #     print("="*70)
# #     print(f"🚀 STARTING PRODUCTION-GRADE BACKTEST ({days_to_test} DAYS)")
# #     print(f"Initial Capital: ₹{config.INITIAL_CAPITAL}")
# #     print("="*70)

# #     for symbol, token in watchlist.items():
# #         print(f"\n🔍 Analyzing {symbol}...")
        
# #         to_date = datetime.now().strftime('%Y-%m-%d %H:%M')
# #         from_date = (datetime.now() - timedelta(days=days_to_test)).strftime('%Y-%m-%d %H:%M')
        
# #         params = {
# #             "exchange": config.EXCHANGE,
# #             "symboltoken": token,
# #             "interval": config.CANDLE_INTERVAL,
# #             "fromdate": from_date,
# #             "todate": to_date
# #         }
        
# #         df = None
# #         # Retry loop to beat the AB1004 "Server Busy" error
# #         for attempt in range(3):
# #             try:
# #                 time.sleep(2.5) # Anti-throttling delay
# #                 response = session.getCandleData(params)
                
# #                 if response and response.get('status') and response.get('data'):
# #                     df = pd.DataFrame(response['data'], columns=['timestamp', 'open', 'high', 'low', 'close', 'volume'])
# #                     for col in ['open', 'high', 'low', 'close', 'volume']:
# #                         df[col] = pd.to_numeric(df[col])
# #                     break 
# #                 else:
# #                     print(f"   ⏳ Attempt {attempt+1} busy. Retrying...")
# #                     time.sleep(5)
# #             except Exception as e:
# #                 print(f"   ❌ Network error: {e}")
# #                 time.sleep(5)

# #         if df is None:
# #             print(f"   ⚠️ Skipping {symbol}: No data found.")
# #             continue

# #         try:
# #             # Load the strategy with all the Professional Filters
# #             strategy = MACDStrategy(config={'strategy_params': config.STRATEGY_PARAMS})
            
# #             # Walk through the data
# #             for i in range(100, len(df)):
# #                 strategy.check_signals(df.iloc[:i+1], symbol)

# #             # Capture stats
# #             net_pnl = strategy.current_capital - strategy.initial_capital
# #             pf = strategy.calculate_profit_factor()
            
# #             overall_results.append({
# #                 "Symbol": symbol,
# #                 "Trades": len(strategy.position_history),
# #                 "PnL": round(net_pnl, 2),
# #                 "PF": pf
# #             })
            
# #         except Exception as e:
# #             print(f"   ❌ Error simulating {symbol}: {e}")

# #     # --- FINAL SUMMARY ---
# #     print("\n" + "="*80)
# #     print(f"🏆 PERFORMANCE LEADERBOARD (Captured in TXT)")
# #     print("="*80)
# #     print(f"{'SYMBOL':<15} | {'TRADES':<8} | {'NET P&L (INR)':<15} | {'PF'}")
# #     print("-" * 80)
    
# #     sorted_results = sorted(overall_results, key=lambda x: x['PnL'], reverse=True)
    
# #     for res in sorted_results:
# #         pf_val = f"{res['PF']:.2f}" if res['PF'] != float('inf') else "∞"
# #         print(f"{res['Symbol']:<15} | {res['Trades']:<8} | {res['PnL']:<15.2f} | {pf_val}")
        
# #     print("-" * 80)
# #     print(f"FINAL PORTFOLIO VALUE: ₹{config.INITIAL_CAPITAL + sum(r['PnL'] for r in overall_results):.2f}")
# #     print("="*80)

# # if __name__ == "__main__":
# #     run_professional_backtest(config.WATCHLIST, days_to_test=60)





# # angel_macd_bot/backtest.py

# import os
# import urllib3
# import sys

# # Forces everything in the script to ignore SSL security checks
# urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
# os.environ['CURL_CA_BUNDLE'] = '' 
# # -------------------------------------------------------------

# import pandas as pd
# # -----------------------------------------------

# import time
# from datetime import datetime, timedelta
# import config
# from smart_auth import get_session
# from trader.strategy import MACDStrategy
# from trader.logger import setup_realtime_log

# def run_professional_backtest(watchlist, days_to_test=60):
#     # This starts the real-time save to the .txt file
#     setup_realtime_log(mode="backtest")
    
#     session = get_session()
#     if not session:
#         print("❌ Failed to start session. Check credentials and SSL settings.")
#         return
    
#     # Secondary SSL disable for the specific session
#     session.verify = False 
    
#     # MASTER WALLET: One strategy for all stocks
#     portfolio_strategy = MACDStrategy(config={'strategy_params': config.STRATEGY_PARAMS})
    
#     print("="*70)
#     print(f"🚀 STARTING HONEST PORTFOLIO BACKTEST ({days_to_test} DAYS)")
#     print(f"Initial Portfolio Capital: ₹{portfolio_strategy.initial_capital:,.2f}")
#     print("="*70)

#     for symbol, token in watchlist.items():
#         print(f"\n🔍 Analyzing {symbol}...")
        
#         to_date = datetime.now().strftime('%Y-%m-%d %H:%M')
#         from_date = (datetime.now() - timedelta(days=days_to_test)).strftime('%Y-%m-%d %H:%M')
        
#         params = {
#             "exchange": config.EXCHANGE, "symboltoken": token,
#             "interval": config.CANDLE_INTERVAL, "fromdate": from_date, "todate": to_date
#         }
        
#         df = None
#         for attempt in range(3):
#             try:
#                 time.sleep(2.5) # Throttling prevention
#                 response = session.getCandleData(params)
#                 if response and response.get('status') and response.get('data'):
#                     df = pd.DataFrame(response['data'], columns=['timestamp', 'open', 'high', 'low', 'close', 'volume'])
#                     for col in ['open', 'high', 'low', 'close', 'volume']:
#                         df[col] = pd.to_numeric(df[col])
#                     break 
#                 else:
#                     print(f"   ⏳ Attempt {attempt+1} failed. Retrying...")
#                     time.sleep(5)
#             except Exception as e:
#                 print(f"   ❌ Network error: {e}")
#                 time.sleep(5)

#         if df is None:
#             print(f"   ⚠️ Skipping {symbol}.")
#             continue

#         try:
#             for i in range(100, len(df)):
#                 portfolio_strategy.check_signals(df.iloc[:i+1], symbol)
#         except Exception as e:
#             print(f"   ❌ Simulation error for {symbol}: {e}")

#     # Final summary (Make sure strategy.py has this method!)
#     portfolio_strategy.get_detailed_summary()

# if __name__ == "__main__":
#     run_professional_backtest(config.WATCHLIST, days_to_test=60)





# angel_macd_bot/backtest.py

import os
import urllib3
import sys

# --- GLOBAL BYPASS: Must stay at the very top ---
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
os.environ['CURL_CA_BUNDLE'] = '' # Force-fixes the [SSL: CERTIFICATE_VERIFY_FAILED] error
# -----------------------------------------------

import pandas as pd
import time
from datetime import datetime, timedelta
import config
from smart_auth import get_session
from trader.strategy import MACDStrategy
from trader.logger import setup_realtime_log

def run_professional_backtest(watchlist, days_to_test=60):
    """
    Simulates a real-world portfolio where one wallet trades multiple stocks.
    """
    # 1. Start real-time logging to terminal AND a .txt file
    setup_realtime_log(mode="backtest")
    
    # 2. Establish Session
    session = get_session()
    if not session:
        print("❌ Login failed. Check your API Key, Client ID, and SSL settings.")
        return
    session.verify = False # Secondary bypass for the specific requests session
    
    # 3. MASTER PORTFOLIO INITIALIZATION
    # We create ONE instance of the strategy to track capital across all stocks.
    portfolio_strategy = MACDStrategy(config={'strategy_params': config.STRATEGY_PARAMS})
    
    print("="*75)
    print(f"🚀 PRODUCTION BACKTEST: {days_to_test} DAYS")
    print(f"Starting Capital: ₹{portfolio_strategy.initial_capital:,.2f}")
    print(f"Max Concurrent Trades: {portfolio_strategy.max_positions}")
    print("="*75)

    for symbol, token in watchlist.items():
        print(f"\n🔍 Analyzing {symbol}...")
        
        # Calculate time window
        to_date = datetime.now().strftime('%Y-%m-%d %H:%M')
        from_date = (datetime.now() - timedelta(days=days_to_test)).strftime('%Y-%m-%d %H:%M')
        
        params = {
            "exchange": config.EXCHANGE,
            "symboltoken": token,
            "interval": config.CANDLE_INTERVAL,
            "fromdate": from_date,
            "todate": to_date
        }
        
        df = None
        # 4. Anti-Throttling Retry Logic
        for attempt in range(3):
            try:
                # Essential sleep to avoid AB1004 rate-limiting
                time.sleep(2.5) 
                
                response = session.getCandleData(params)
                
                if response and response.get('status') and response.get('data'):
                    df = pd.DataFrame(response['data'], columns=['timestamp', 'open', 'high', 'low', 'close', 'volume'])
                    for col in ['open', 'high', 'low', 'close', 'volume']:
                        df[col] = pd.to_numeric(df[col])
                    break 
                else:
                    msg = response.get('message', 'Server Busy')
                    print(f"   ⏳ Attempt {attempt+1} failed ({msg}). Retrying in 5s...")
                    time.sleep(5)
            except Exception as e:
                print(f"   ❌ Network error: {e}")
                time.sleep(5)

        if df is None:
            print(f"   ⚠️ Skipping {symbol} (Could not fetch data).")
            continue

        # 5. RUN THE SIMULATION
        try:
            # We start at index 100 to allow indicators (EMA, MACD) to compute properly
            for i in range(100, len(df)):
                # Passing the cumulative window to the shared portfolio_strategy
                portfolio_strategy.check_signals(df.iloc[:i+1], symbol)
                
        except Exception as e:
            print(f"   ❌ Error simulating {symbol}: {e}")

    # 6. FINAL DETAILED REPORT
    # This calls the method we added to strategy.py to show KEEP/DISCARD status
    portfolio_strategy.get_detailed_summary()

if __name__ == "__main__":
    run_professional_backtest(config.WATCHLIST, days_to_test=60)
