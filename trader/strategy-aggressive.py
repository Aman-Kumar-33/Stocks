# angel_macd_bot/trader/strategy.py

import pandas as pd
import numpy as np
import pandas_ta as ta
from typing import Tuple, Optional, Dict, List
from datetime import datetime, timedelta

class AggressiveMACDStrategy:
    """High-Frequency MACD Strategy for Daily Trading"""
    
    def __init__(self, config: Optional[Dict] = None):
        # AGGRESSIVE PARAMETERS FOR MORE FREQUENT TRADES
        self.fast_len = 8      # Faster MACD
        self.slow_len = 21     # Slower than default for better signals
        self.signal_len = 5    # Faster signal line
        self.trend_ema_len = 20  # Shorter trend filter (20-period EMA)
        self.atr_len = 10      # Faster ATR
        self.atr_mult = 1.8    # Tighter stop (1.8x ATR)
        self.peak_lookback = 2  # Quicker peak detection
        self.risk_per_trade = 1.5  # Lower risk per trade but more trades
        self.max_positions = 5   # Allow more concurrent positions
        self.min_profit_pct = 0.3  # Take profit at 0.3%
        self.take_profit_ratio = 1.5  # 1.5:1 reward:risk
        
        # Additional filters for better entries
        self.rsi_period = 14
        self.rsi_oversold = 40
        self.rsi_overbought = 60
        self.volume_multiplier = 1.0  # Lower volume requirement
        
        # Momentum filters
        self.use_momentum = True
        self.momentum_period = 10
        
        # State Management
        self.active_positions = {}
        self.position_history = []
        self.trade_count = 0
        self.daily_trades = 0
        self.last_trade_date = None
        
        # Load config
        if config:
            self._load_config(config)
    
    def _load_config(self, config: Dict):
        params = config.get('strategy_params', {})
        for key, value in params.items():
            if hasattr(self, key):
                setattr(self, key, value)
    
    def calculate_indicators(self, df: pd.DataFrame) -> pd.DataFrame:
        """Calculate ALL indicators in one pass for speed"""
        df = df.copy()
        
        # 1. PRICE-BASED INDICATORS
        # Faster MACD
        macd = df.ta.macd(fast=self.fast_len, slow=self.slow_len, signal=self.signal_len)
        if macd is not None:
            df = pd.concat([df, macd], axis=1)
            # Rename columns
            if 'MACD_8_21_5' in df.columns:
                df.rename(columns={
                    'MACD_8_21_5': 'macd_line',
                    'MACDs_8_21_5': 'macd_signal',
                    'MACDh_8_21_5': 'macd_hist'
                }, inplace=True)
        
        # Shorter trend EMA
        df['ema_fast'] = ta.ema(df['close'], length=self.trend_ema_len)
        df['ema_slow'] = ta.ema(df['close'], length=50)  # For trend confirmation
        
        # 2. MOMENTUM INDICATORS (for entry confirmation)
        df['rsi'] = ta.rsi(df['close'], length=self.rsi_period)
        df['momentum'] = df['close'] / df['close'].shift(self.momentum_period) - 1
        
        # 3. VOLATILITY & VOLUME
        df['atr'] = ta.atr(df['high'], df['low'], df['close'], length=self.atr_len)
        df['volatility'] = df['atr'] / df['close'] * 100
        
        # Volume with lower threshold
        df['volume_sma'] = ta.s