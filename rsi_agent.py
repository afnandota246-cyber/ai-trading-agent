import os
import requests
import yfinance as yf
import pandas as pd
from alpaca.trading.client import TradingClient
from alpaca.trading.requests import MarketOrderRequest
from alpaca.trading.enums import OrderSide, TimeInForce

API_KEY = "PKD6MFY2RDL3YCAWGJTS5KRAUY"
API_SECRET = "8YkfdAdbbwG4y2QCvCxcrAkz7MBAjhFUtdBjCPDhb1Dw"

TELEGRAM_TOKEN = "9136599866:AAGGXJmdilzAQ1W0L4WWmzU85VsZ3_niLog"
TELEGRAM_CHAT_ID = "1466036188"

def send_telegram(message):
    try:
        url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
        payload = {"chat_id": TELEGRAM_CHAT_ID, "text": message}
        requests.post(url, json=payload, timeout=10)
    except Exception as e:
        print(f"Failed to send Telegram notification: {e}")

def calculate_rsi(series, period=14):
    delta = series.diff()
    gain = (delta.where(delta > 0, 0)).rolling(window=period).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(window=period).mean()
    rs = gain / loss
    return 100 - (100 / (1 + rs))

def run_rsi_agent():
    log_msg = "🤖 RSI Trading Agent running check...\n"
    symbol = "SPY"
    
    df = yf.download(symbol, period="3mo", interval="1d", progress=False)
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)
        
    if df.empty:
        error_msg = "Error: Could not fetch market data."
        print(error_msg)
        send_telegram(log_msg + error_msg)
        return

    df['RSI'] = calculate_rsi(df['Close'], 14)
    latest_rsi = df['RSI'].iloc[-1]
    latest_close = df['Close'].iloc[-1]
    
    log_msg += f"[{symbol}] Close: ${latest_close:,.2f} | RSI: {latest_rsi:.2f}\n"
    
    trading_client = TradingClient(API_KEY, API_SECRET, paper=True)
    
    positions = trading_client.get_all_positions()
    has_position = any(p.symbol == symbol for p in positions)
    current_qty = int(positions[0].qty) if has_position else 0
    
    log_msg += f"Position: {current_qty} shares\n"
    
    BUY_THRESHOLD = 30.0
    SELL_THRESHOLD = 60.0
    
    if latest_rsi < BUY_THRESHOLD and not has_position:
        action_msg = f"[Decision]: RSI ({latest_rsi:.2f}) < {BUY_THRESHOLD} (Oversold). Buying 1 share..."
        log_msg += action_msg
        print(action_msg)
        order_data = MarketOrderRequest(
            symbol=symbol,
            qty=1,
            side=OrderSide.BUY,
            time_in_force=TimeInForce.GTC
        )
        order = trading_client.submit_order(order_data)
        log_msg += f"\n✅ Buy order submitted! ID: {order.id}"
        
    elif latest_rsi > SELL_THRESHOLD and has_position:
        action_msg = f"[Decision]: RSI ({latest_rsi:.2f}) > {SELL_THRESHOLD} (Overbought). Selling position..."
        log_msg += action_msg
        print(action_msg)
        order_data = MarketOrderRequest(
            symbol=symbol,
            qty=current_qty,
            side=OrderSide.SELL,
            time_in_force=TimeInForce.GTC
        )
        order = trading_client.submit_order(order_data)
        log_msg += f"\n✅ Sell order submitted! ID: {order.id}"
        
    else:
        action_msg = f"[Decision]: RSI ({latest_rsi:.2f}) in neutral zone. Holding."
        log_msg += action_msg
        print(action_msg)
        
    # Send full summary to Telegram
    send_telegram(log_msg)

if __name__ == "__main__":
    run_rsi_agent()
