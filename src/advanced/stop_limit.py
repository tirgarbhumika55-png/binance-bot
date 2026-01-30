import sys
import os
# Add parent directory to path to import utils
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils import get_binance_client, logger
from binance.enums import *
from binance.exceptions import BinanceAPIException

def place_stop_limit_order(symbol, side, quantity, stop_price, limit_price):
    """Places a STOP_LIMIT order on Binance Futures."""
    from utils import validate_input
    try:
        validate_input(symbol, quantity, price=limit_price, stop_price=stop_price)
        client = get_binance_client()
        logger.info(f"Attempting to place STOP_LIMIT {side} order for {quantity} {symbol}. Stop: {stop_price}, Limit: {limit_price}")
        
        # STOP or STOP_MARKET or TAKE_PROFIT or TAKE_PROFIT_MARKET
        # For a stop limit, we use FUTURE_ORDER_TYPE_STOP
        order = client.futures_create_order(
            symbol=symbol,
            side=side.upper(),
            type=FUTURE_ORDER_TYPE_STOP,
            quantity=quantity,
            price=limit_price,
            stopPrice=stop_price,
            timeInForce=TIME_IN_FORCE_GTC
        )
        
        logger.info(f"Stop-Limit Order successful! OrderID: {order.get('orderId')}")
        print(f"Success: {order}")
        return order
    except BinanceAPIException as e:
        logger.error(f"Binance API Error: {e.status_code} - {e.message}")
        print(f"Error: {e.message}")
    except Exception as e:
        logger.error(f"Unexpected error: {str(e)}")
        print(f"Error: {str(e)}")

if __name__ == "__main__":
    if len(sys.argv) < 6:
        print("Usage: python stop_limit.py <SYMBOL> <SIDE> <QUANTITY> <STOP_PRICE> <LIMIT_PRICE>")
        sys.exit(1)
        
    symbol = sys.argv[1]
    side = sys.argv[2]
    quantity = sys.argv[3]
    stop_price = sys.argv[4]
    limit_price = sys.argv[5]
    
    place_stop_limit_order(symbol, side, quantity, stop_price, limit_price)
