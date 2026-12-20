import yfinance as yf
import pandas as pd
import numpy as np

def calculate_rsi(series, period=14):
    delta = series.diff()
    gain = (delta.where(delta > 0, 0)).rolling(window=period).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(window=period).mean()
    rs = gain / loss
    return 100 - (100 / (1 + rs))

def optimize_rsi():
    print("Downloading 5 years of historical data for SPY to optimize RSI strategy...\n")
    df = yf.download("SPY", period="5y", interval="1d", progress=False)
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)
        
    if df.empty:
        print("Failed to fetch data.")
        return

    initial_capital = 10000.0
    df['Market_Return'] = df['Close'].pct_change()
    df['RSI'] = calculate_rsi(df['Close'], 14)
    
    # Test combinations of buy/sell RSI thresholds
    buy_thresholds = [25, 30, 35, 40]
    sell_thresholds = [60, 65, 70, 75]
    
    results = []
    
    for b_thresh in buy_thresholds:
        for s_thresh in sell_thresholds:
            current_pos = 0
            signals = []
            for rsi_val in df['RSI']:
                if pd.isna(rsi_val):
                    signals.append(0)
                    continue
                if rsi_val < b_thresh:
                    current_pos = 1
                elif rsi_val > s_thresh:
                    current_pos = 0
                signals.append(current_pos)
                
            df['Signal'] = signals
            df['Strategy_Return'] = df['Market_Return'] * df['Signal'].shift(1)
            
            # Clean temp calculation
            temp_df = df.dropna()
            val_series = initial_capital * (1 + temp_df['Strategy_Return']).cumprod()
            final_val = val_series.iloc[-1]
            total_ret = ((final_val / initial_capital) - 1) * 100
            rolling_max = val_series.cummax()
            max_dd = ((val_series - rolling_max) / rolling_max).min() * 100
            trades = int(temp_df['Signal'].diff().abs().sum())
            
            results.append({
                'Buy_Thresh': b_thresh,
                'Sell_Thresh': s_thresh,
                'Final_Value': final_val,
                'Return': total_ret,
                'Max_DD': max_dd,
                'Trades': trades
            })
            
    res_df = pd.DataFrame(results).sort_values(by='Final_Value', ascending=False)
    
    print("=" * 70)
    print(f"{'Buy Thresh':<12} | {'Sell Thresh':<12} | {'Final Value':<12} | {'Return':<8} | {'Max DD':<8} | {'Trades'}")
    print("=" * 70)
    for idx, row in res_df.iterrows():
        print(f"{row['Buy_Thresh']:<12} | {row['Sell_Thresh']:<12} | ${row['Final_Value']:<11,.2f} | {row['Return']:>6.2f}% | {row['Max_DD']:>6.2f}% | {int(row['Trades'])}")
    print("=" * 70)

if __name__ == "__main__":
    optimize_rsi()
