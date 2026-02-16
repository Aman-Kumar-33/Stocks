# # # # angel_macd_bot/trader/logger.py

# # # import csv
# # # import os
# # # from datetime import datetime

# # # LOG_FILE = "trade_log.csv"

# # # def init_log():
# # #     """Creates the log file header if it doesn't exist."""
# # #     if not os.path.exists(LOG_FILE):
# # #         with open(LOG_FILE, 'w', newline='') as f:
# # #             writer = csv.writer(f)
# # #             writer.writerow(["Timestamp", "Symbol", "Action", "Price", "StopLoss", "Profit_Loss", "Balance"])

# # # def log_trade(symbol, action, price, balance, sl=None, pl=0):
# # #     """Appends a trade entry or exit to the CSV."""
# # #     with open(LOG_FILE, 'a', newline='') as f:
# # #         writer = csv.writer(f)
# # #         writer.writerow([
# # #             datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
# # #             symbol, action, round(price, 2), 
# # #             round(sl, 2) if sl else "", 
# # #             round(pl, 2), round(balance, 2)
# # #         ])
# # #     print(f"--- LOGGED {action} for {symbol} at {price} | Current Balance: {round(balance, 2)} ---")
# # # angel_macd_bot/trader/logger.py
# # import sys
# # import os

# # class DualLogger:
# #     def __init__(self, filename):
# #         self.terminal = sys.stdout
# #         self.log = open(filename, "a", encoding="utf-8")

# #     def write(self, message):
# #         self.terminal.write(message)
# #         self.log.write(message)
# #         self.log.flush()  # Ensures real-time writing even if the bot crashes

# #     def flush(self):
# #         # Mandatory for compatibility with sys.stdout
# #         self.terminal.flush()
# #         self.log.flush()

# # def setup_realtime_log(mode="live"):
# #     filename = f"log_{mode}_{os.getpid()}.txt"
# #     sys.stdout = DualLogger(filename)
# #     print(f"📝 Real-time logging initialized: {filename}")



# # angel_macd_bot/trader/logger.py
# import sys
# import os
# from datetime import datetime  # <--- THIS WAS MISSING

# class DualLogger:
#     def __init__(self, filename):
#         self.terminal = sys.stdout
#         self.log = open(filename, "a", encoding="utf-8")

#     def write(self, message):
#         self.terminal.write(message)
#         self.log.write(message)
#         self.log.flush()

#     def flush(self):
#         self.terminal.flush()
#         self.log.flush()

# def setup_realtime_log(mode="backtest"):
#     """Initializes the dual-logging system."""
#     log_folder = "logs"
#     if not os.path.exists(log_folder):
#         os.makedirs(log_folder)
        
#     # Correctly formatted timestamp
#     timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
#     filename = f"{log_folder}/log_{mode}_{timestamp}.txt"
    
#     sys.stdout = DualLogger(filename)
#     print(f"📝 Real-time logging initialized: {filename}")





# angel_macd_bot/trader/logger.py
import sys
import os
from datetime import datetime

class DualLogger:
    def __init__(self, filename):
        self.terminal = sys.stdout
        self.log = open(filename, "a", encoding="utf-8")

    def write(self, message):
        self.terminal.write(message)
        self.log.write(message)
        self.log.flush()  # <--- Forces real-time save

    def flush(self):
        self.terminal.flush()
        self.log.flush()

def setup_realtime_log(mode="backtest"):
    log_folder = "logs"
    if not os.path.exists(log_folder):
        os.makedirs(log_folder)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{log_folder}/log_{mode}_{timestamp}.txt"
    sys.stdout = DualLogger(filename)
    print(f"📝 Real-time logging initialized: {filename}")