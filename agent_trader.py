import os
from alpaca.trading.client import TradingClient
from alpaca.data.historical import StockHistoricalDataClient
from alpaca.data.requests import StockLatestQuoteRequest
from alpaca.trading.requests import MarketOrderRequest
from alpaca.trading.enums import OrderSide, TimeInForce

# 1. Set your API credentials
API_KEY = "PKD6MFY2RDL3YCAWGJTS5KRAUY"
API_SECRET = "8YkfdAdbbwG4y2QCvCxcrAkz7MBAjhFUtdBjCPDhb1Dw"

def run_agent():
    print("AI Trading Agent starting up...")
    
    # Initialize clients for Paper Trading
    trading_client = TradingClient(API_KEY, API_SECRET, paper=True)
    data_client = StockHistoricalDataClient(API_KEY, API_SECRET)
    
    # 2. Check Account Status
    account = trading_client.get_account()
    print(f"\n--- Account Info ---")
    print(f"Status: {account.status}")
    print(f"Cash Available: ${float(account.cash):,.2f}")
    print(f"Portfolio Equity: ${float(account.equity):,.2f}")
    
    # 3. Check Current Positions (Stocks you currently own)
    positions = trading_client.get_all_positions()
    print(f"\n--- Current Positions ---")
    if not positions:
        print("You currently hold no stocks.")
    else:
        for p in positions:
            print(f"- {p.symbol}: {p.qty} shares (Market Value: ${float(p.market_value):,.2f})")
            
    # 4. Check Latest Market Price for SPY (ETF)
    symbol = "SPY"
    quote_request = StockLatestQuoteRequest(symbol_or_symbols=[symbol])
    latest_quote = data_client.get_stock_latest_quote(quote_request)
    spy_price = latest_quote[symbol].bid_price
    print(f"\n--- Market Data ---")
    print(f"Latest {symbol} Price: ${spy_price:,.2f}")
    
    # 5. Simple Agent Logic (Demo decision)
    # For demonstration: If we have zero SPY positions, let's buy 1 share as our first paper trade!
    has_spy = any(p.symbol == symbol for p in positions)
    
    if not has_spy:
        print(f"\n[Decision]: You don't own any {symbol} yet. Placing a paper order to buy 1 share...")
        
        # Prepare market order request
        order_data = MarketOrderRequest(
            symbol=symbol,
            qty=1,
            side=OrderSide.BUY,
            time_in_force=TimeInForce.GTC
        )
        
        # Submit order
        order = trading_client.submit_order(order_data)
        print(f"Order submitted successfully! Order ID: {order.id}")
    else:
        print(f"\n[Decision]: You already own {symbol}. Holding position.")

if __name__ == "__main__":
    run_agent()
