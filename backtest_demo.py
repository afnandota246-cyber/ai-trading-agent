import yfinance as yf
import pandas as pd
import numpy as np

def run_backtest():
    print("Running historical backtest for SPY over the past 5 years (including bear markets)...")
    
    # 1. Download 5 years of historical daily data for SPY
    df = yf.download("SPY", period="5y", interval="1d", progress=False)
    
    # Handle multi-index columns if returned by yfinance
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)
        
    if df.empty:
        print("Failed to fetch historical data.")
        return

    # 2. Strategy: Moving Average Crossover (SMA20 vs SMA50)
    df['SMA20'] = df['Close'].rolling(window=20).mean()
    df['SMA50'] = df['Close'].rolling(window=50).mean()
    
    # Generate signal: 1 when SMA20 > SMA50 (Bullish), 0 when SMA20 <= SMA50 (Bearish)
    df['Signal'] = 0
    df.loc[df['SMA20'] > df['SMA50'], 'Signal'] = 1
    
    # Lookahead bias check: shift(1) ensures we use yesterday's signal to trade today's return
    df['Market_Return'] = df['Close'].pct_change()
    df['Strategy_Return'] = df['Market_Return'] * df['Signal'].shift(1)
    
    # Count trades: Whenever the signal changes from 0 to 1 or 1 to 0
    df['Trade_Change'] = df['Signal'].diff().abs()
    total_trades = int(df['Trade_Change'].sum())
    
    # Drop missing values
    df = df.dropna()
    
    # Calculate cumulative returns starting with $10,000
    initial_capital = 10000.0
    df['Buy_Hold_Value'] = initial_capital * (1 + df['Market_Return']).cumprod()
    df['Strategy_Value'] = initial_capital * (1 + df['Strategy_Return']).cumprod()
    
    # Calculate Max Drawdown for Strategy
    rolling_max = df['Strategy_Value'].cummax()
    drawdown = (df['Strategy_Value'] - rolling_max) / rolling_max
    max_drawdown = drawdown.min() * 100
    
    # Calculate Max Drawdown for Buy & Hold
    bh_rolling_max = df['Buy_Hold_Value'].cummax()
    bh_drawdown = (df['Buy_Hold_Value'] - bh_rolling_max) / bh_rolling_max
    bh_max_drawdown = bh_drawdown.min() * 100
    
    final_buy_hold = df['Buy_Hold_Value'].iloc[-1]
    final_strategy = df['Strategy_Value'].iloc[-1]
    
    print("\n--- Backtest Results (Past 5 Years) ---")
    print(f"Starting Capital: ${initial_capital:,.2f}")
    print(f"\n[Buy & Hold]")
    print(f"  Final Value: ${final_buy_hold:,.2f} ({((final_buy_hold/initial_capital)-1)*100:.2f}%)")
    print(f"  Max Drawdown: {bh_max_drawdown:.2f}%")
    
    print(f"\n[AI Moving Average Strategy (SMA20/SMA50)]")
    print(f"  Final Value: ${final_strategy:,.2f} ({((final_strategy/initial_capital)-1)*100:.2f}%)")
    print(f"  Max Drawdown: {max_drawdown:.2f}%")
    print(f"  Total Trades: {total_trades}")

if __name__ == "__main__":
    run_backtest()
