import yfinance as yf
import pandas as pd
from alpaca.trading.client import TradingClient
from alpaca.trading.requests import MarketOrderRequest
from alpaca.trading.enums import OrderSide, TimeInForce

# Hardcoded Alpaca Paper Trading Credentials (Safe for Paper Trading)
API_KEY = "PKD6MFY2RDL3YCAWGJTS5KRAUY"
API_SECRET = "8YkfdAdbbwG4y2QCvCxcrAkz7MBAjhFUtdBjCPDhb1Dw"

def calculate_rsi(series, period=14):
    delta = series.diff()
    gain = (delta.where(delta > 0, 0)).rolling(window=period).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(window=period).mean()
    rs = gain / loss
    return 100 - (100 / (1 + rs))

def run_rsi_agent():
    print("RSI Trading Agent running check...")
    
    symbol = "SPY"
    
    df = yf.download(symbol, period="3mo", interval="1d", progress=False)
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)
        
    if df.empty:
        print("Error: Could not fetch market data.")
        return

    df['RSI'] = calculate_rsi(df['Close'], 14)
    latest_rsi = df['RSI'].iloc[-1]
    latest_close = df['Close'].iloc[-1]
    
    print(f"[{symbol}] Latest Close: ${latest_close:,.2f} | Latest RSI: {latest_rsi:.2f}")
    
    trading_client = TradingClient(API_KEY, API_SECRET, paper=True)
    
    positions = trading_client.get_all_positions()
    has_position = any(p.symbol == symbol for p in positions)
    current_qty = int(positions[0].qty) if has_position else 0
    
    print(f"Current Alpaca Position in {symbol}: {current_qty} shares")
    
    BUY_THRESHOLD = 30.0
    SELL_THRESHOLD = 60.0
    
    if latest_rsi < BUY_THRESHOLD and not has_position:
        print(f"[Decision]: RSI ({latest_rsi:.2f}) is below {BUY_THRESHOLD} (Oversold). Buying 1 share...")
        order_data = MarketOrderRequest(
            symbol=symbol,
            qty=1,
            side=OrderSide.BUY,
            time_in_force=TimeInForce.GTC
        )
        order = trading_client.submit_order(order_data)
        print(f"Buy order submitted! ID: {order.id}")
        
    elif latest_rsi > SELL_THRESHOLD and has_position:
        print(f"[Decision]: RSI ({latest_rsi:.2f}) is above {SELL_THRESHOLD} (Overbought). Selling position...")
        order_data = MarketOrderRequest(
            symbol=symbol,
            qty=current_qty,
            side=OrderSide.SELL,
            time_in_force=TimeInForce.GTC
        )
        order = trading_client.submit_order(order_data)
        print(f"Sell order submitted! ID: {order.id}")
        
    else:
        print(f"[Decision]: RSI ({latest_rsi:.2f}) is in neutral zone or conditions not met. Holding position.")

if __name__ == "__main__":
    run_rsi_agent()
