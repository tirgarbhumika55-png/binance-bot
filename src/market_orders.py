import sys
from utils import get_binance_client, logger
from binance.enums import *
from binance.exceptions import BinanceAPIException

def place_market_order(symbol, side, quantity):
    """Places a market order on Binance Futures."""
    from utils import validate_input
    try:
        validate_input(symbol, quantity)
        client = get_binance_client()
        logger.info(f"Attempting to place MARKET {side} order for {quantity} {symbol}")
        
        order = client.futures_create_order(
            symbol=symbol,
            side=side.upper(),
            type=ORDER_TYPE_MARKET,
            quantity=quantity
        )
        
        logger.info(f"Order successful! OrderID: {order.get('orderId')}")
        print(f"Success: {order}")
        return order
    except BinanceAPIException as e:
        logger.error(f"Binance API Error: {e.status_code} - {e.message}")
        print(f"Error: {e.message}")
    except Exception as e:
        logger.error(f"Unexpected error: {str(e)}")
        print(f"Error: {str(e)}")

if __name__ == "__main__":
    if len(sys.argv) < 4:
        print("Usage: python market_orders.py <SYMBOL> <SIDE> <QUANTITY>")
        sys.exit(1)
        
    symbol = sys.argv[1]
    side = sys.argv[2]
    quantity = sys.argv[3]
    
    place_market_order(symbol, side, quantity)
