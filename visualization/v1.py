import re
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mtick

def parse_log_file(file_path):
    """
    Parses the trading log file to extract trade results.
    Handles split lines where Wallet balance might appear on the next line.
    """
    trades = []
    
    # Regex patterns
    # Matches: ✅ EXIT SYMBOL (REASON) | PnL: ₹123.45
    exit_pattern = re.compile(r"EXIT\s+([A-Z0-9-]+)\s+\((.*?)\).*?PnL:\s*₹?([-\d.]+)")
    # Matches: Wallet: ₹12345.67
    wallet_pattern = re.compile(r"Wallet:\s*₹?([-\d.]+)")

    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            lines = f.readlines()

        current_trade = {}
        
        for i, line in enumerate(lines):
            # 1. Check for EXIT line
            exit_match = exit_pattern.search(line)
            if exit_match:
                current_trade = {
                    'Symbol': exit_match.group(1),
                    'Reason': exit_match.group(2), # TAKE_PROFIT or STOP_LOSS
                    'PnL': float(exit_match.group(3)),
                    'Wallet': None
                }
                
                # 2. Check for Wallet on the SAME line
                wallet_match = wallet_pattern.search(line)
                if wallet_match:
                    current_trade['Wallet'] = float(wallet_match.group(1))
                    trades.append(current_trade)
                    current_trade = {} # Reset
                else:
                    # 3. If Wallet not on same line, look ahead 1-2 lines
                    # (Handles formatting where wallet is printed on new line)
                    for j in range(1, 3):
                        if i + j < len(lines):
                            next_line = lines[i+j]
                            wallet_next = wallet_pattern.search(next_line)
                            if wallet_next:
                                current_trade['Wallet'] = float(wallet_next.group(1))
                                trades.append(current_trade)
                                current_trade = {}
                                break
        
        return pd.DataFrame(trades)

    except FileNotFoundError:
        print(f"Error: The file '{file_path}' was not found.")
        return pd.DataFrame()

def generate_graphs(df):
    if df.empty:
        print("No trades found to plot.")
        return

    # Set styling
    plt.style.use('ggplot')
    
    # --- FIGURE 1: EQUITY CURVE ---
    plt.figure(figsize=(12, 6))
    
    # Create trade counter for X-axis
    df['Trade_Count'] = range(1, len(df) + 1)
    
    plt.plot(df['Trade_Count'], df['Wallet'], label='Portfolio Value', color='#2ecc71', linewidth=2)
    plt.title('Account Equity Curve (60 Days)', fontsize=16)
    plt.xlabel('Number of Trades')
    plt.ylabel('Wallet Balance (₹)')
    plt.grid(True, linestyle='--', alpha=0.7)
    
    # Format Y-axis as currency
    fmt = '₹{x:,.0f}'
    tick = mtick.StrMethodFormatter(fmt)
    plt.gca().yaxis.set_major_formatter(tick)
    plt.legend()
    plt.tight_layout()
    plt.show()

    # --- FIGURE 2: PnL BY SYMBOL ---
    plt.figure(figsize=(12, 8))
    
    # Group by Symbol and sum PnL
    symbol_pnl = df.groupby('Symbol')['PnL'].sum().sort_values()
    
    # Color bars: Green for profit, Red for loss
    colors = ['#e74c3c' if x < 0 else '#2ecc71' for x in symbol_pnl]
    
    bars = plt.barh(symbol_pnl.index, symbol_pnl.values, color=colors)
    plt.title('Net P&L by Symbol', fontsize=16)
    plt.xlabel('Net P&L (₹)')
    plt.axvline(0, color='black', linewidth=0.8) # Zero line
    
    # Add labels to bars
    for bar in bars:
        width = bar.get_width()
        label_x_pos = width + (50 if width > 0 else -250)
        plt.text(label_x_pos, bar.get_y() + bar.get_height()/2, f'{width:.0f}', va='center')

    plt.tight_layout()
    plt.show()

    # --- FIGURE 3: WIN/LOSS RATIO ---
    plt.figure(figsize=(8, 8))
    
    # categorize reasons strictly
    win_count = len(df[df['PnL'] > 0])
    loss_count = len(df[df['PnL'] <= 0])
    
    plt.pie([win_count, loss_count], 
            labels=[f'Wins ({win_count})', f'Losses ({loss_count})'], 
            autopct='%1.1f%%', 
            colors=['#2ecc71', '#e74c3c'], 
            startangle=90, 
            explode=(0.05, 0),
            shadow=True)
            
    plt.title('Win/Loss Distribution (by Trade Count)', fontsize=16)
    plt.tight_layout()
    plt.show()

# --- MAIN EXECUTION ---
if __name__ == "__main__":
    # Replace with your actual filename
    file_name = "log_backtest_20260216_103927.txt" 
    
    print(f"Reading {file_name}...")
    df = parse_log_file(file_name)
    
    if not df.empty:
        print(f"Successfully parsed {len(df)} trades.")
        print(f"Final Wallet Balance: ₹{df['Wallet'].iloc[-1]:.2f}")
        print(f"Total PnL: ₹{df['PnL'].sum():.2f}")
        generate_graphs(df)
    else:
        print("Could not extract data. Check the file format.")