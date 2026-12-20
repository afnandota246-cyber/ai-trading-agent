import yfinance as yf
import pandas as pd
import numpy as np

def calculate_rsi(series, period=14):
    delta = series.diff()
    gain = (delta.where(delta > 0, 0)).rolling(window=period).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(window=period).mean()
    rs = gain / loss
    return 100 - (100 / (1 + rs))

def run_comparison():
    print("Downloading 5 years of historical data for SPY and running multi-strategy comparison...\n")
    
    df = yf.download("SPY", period="5y", interval="1d", progress=False)
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)
        
    if df.empty:
        print("Failed to fetch data.")
        return

    initial_capital = 10000.0
    df['Market_Return'] = df['Close'].pct_change()
    
    # 1. Buy & Hold
    df['BH_Val'] = initial_capital * (1 + df['Market_Return']).cumprod()
    
    # 2. Moving Average Crossover (SMA20 / SMA50)
    df['SMA20'] = df['Close'].rolling(window=20).mean()
    df['SMA50'] = df['Close'].rolling(window=50).mean()
    df['Signal_SMA'] = 0
    df.loc[df['SMA20'] > df['SMA50'], 'Signal_SMA'] = 1
    df['Ret_SMA'] = df['Market_Return'] * df['Signal_SMA'].shift(1)
    df['SMA_Val'] = initial_capital * (1 + df['Ret_SMA'].fillna(0)).cumprod()
    trades_sma = int(df['Signal_SMA'].diff().abs().sum())
    
    # 3. RSI Mean Reversion (Buy when RSI < 30, Exit when RSI > 70)
    df['RSI'] = calculate_rsi(df['Close'], 14)
    df['Signal_RSI'] = 0
    current_pos = 0
    signals_rsi = []
    for rsi_val in df['RSI']:
        if pd.isna(rsi_val):
            signals_rsi.append(0)
            continue
        if rsi_val < 35:
            current_pos = 1
        elif rsi_val > 65:
            current_pos = 0
        signals_rsi.append(current_pos)
    df['Signal_RSI'] = signals_rsi
    df['Ret_RSI'] = df['Market_Return'] * df['Signal_RSI'].shift(1)
    df['RSI_Val'] = initial_capital * (1 + df['Ret_RSI'].fillna(0)).cumprod()
    trades_rsi = int(df['Signal_RSI'].diff().abs().sum())
    
    # 4. Volatility Breakout (Buy when Close > 20-day High)
    df['High20'] = df['High'].rolling(window=20).max()
    df['Signal_Breakout'] = 0
    df.loc[df['Close'] > df['High20'].shift(1), 'Signal_Breakout'] = 1
    # Hold for 5 days or until breakout ends (simple implementation: hold when Close > SMA20 after breakout)
    df['Ret_Breakout'] = df['Market_Return'] * df['Signal_Breakout'].shift(1)
    df['Breakout_Val'] = initial_capital * (1 + df['Ret_Breakout'].fillna(0)).cumprod()
    trades_breakout = int(df['Signal_Breakout'].diff().abs().sum())

    # Drop NaNs for metrics
    df = df.dropna()

    def get_metrics(val_series, trades):
        final_val = val_series.iloc[-1]
        total_ret = ((final_val / initial_capital) - 1) * 100
        rolling_max = val_series.cummax()
        max_dd = ((val_series - rolling_max) / rolling_max).min() * 100
        return final_val, total_ret, max_dd, trades

    bh_final, bh_ret, bh_dd, _ = get_metrics(df['BH_Val'], 0)
    sma_final, sma_ret, sma_dd, _ = get_metrics(df['SMA_Val'], trades_sma)
    rsi_final, rsi_ret, rsi_dd, _ = get_metrics(df['RSI_Val'], trades_rsi)
    bo_final, bo_ret, bo_dd, _ = get_metrics(df['Breakout_Val'], trades_breakout)

    print("=" * 60)
    print(f"{'Strategy':<30} | {'Final Value':<12} | {'Return':<8} | {'Max DD':<8} | {'Trades'}")
    print("=" * 60)
    print(f"{'1. Buy & Hold':<30} | ${bh_final:<11,.2f} | {bh_ret:>6.2f}% | {bh_dd:>6.2f}% | 0")
    print(f"{'2. Moving Average (SMA20/50)':<30} | ${sma_final:<11,.2f} | {sma_ret:>6.2f}% | {sma_dd:>6.2f}% | {trades_sma}")
    print(f"{'3. RSI Mean Reversion':<30} | ${rsi_final:<11,.2f} | {rsi_ret:>6.2f}% | {rsi_dd:>6.2f}% | {trades_rsi}")
    print(f"{'4. Volatility Breakout':<30} | ${bo_final:<11,.2f} | {bo_ret:>6.2f}% | {bo_dd:>6.2f}% | {trades_breakout}")
    print("=" * 60)

if __name__ == "__main__":
    run_comparison()
