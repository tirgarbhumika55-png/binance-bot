import sys
from utils import get_binance_client, logger
from binance.enums import *
from binance.exceptions import BinanceAPIException

def place_limit_order(symbol, side, quantity, price):
    """Places a limit order on Binance Futures."""
    from utils import validate_input
    try:
        validate_input(symbol, quantity, price=price)
        client = get_binance_client()
        # TimeInForce GTC (Good Til Cancelled) is standard for limit orders
        logger.info(f"Attempting to place LIMIT {side} order for {quantity} {symbol} at price {price}")
        
        order = client.futures_create_order(
            symbol=symbol,
            side=side.upper(),
            type=ORDER_TYPE_LIMIT,
            timeInForce=TIME_IN_FORCE_GTC,
            quantity=quantity,
            price=price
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
    if len(sys.argv) < 5:
        print("Usage: python limit_orders.py <SYMBOL> <SIDE> <QUANTITY> <PRICE>")
        sys.exit(1)
        
    symbol = sys.argv[1]
    side = sys.argv[2]
    quantity = sys.argv[3]
    price = sys.argv[4]
    
    place_limit_order(symbol, side, quantity, price)
