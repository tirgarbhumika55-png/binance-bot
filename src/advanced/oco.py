import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils import get_binance_client, logger
from binance.enums import *
from binance.exceptions import BinanceAPIException

def place_oco_like_order(symbol, side, quantity, tp_price, sl_price):
    """
    Simulates OCO by placing a Market order followed by 
    Take Profit and Stop Loss orders.
    """
    from utils import validate_input
    try:
        validate_input(symbol, quantity)
        validate_input(symbol, quantity, stop_price=tp_price)
        validate_input(symbol, quantity, stop_price=sl_price)
        client = get_binance_client()
        logger.info(f"Step 1: Placing Entry Market Order for {symbol} {side} {quantity}")
        entry_order = client.futures_create_order(
            symbol=symbol,
            side=side.upper(),
            type=ORDER_TYPE_MARKET,
            quantity=quantity
        )
        logger.info(f"Entry Order successful! OrderID: {entry_order.get('orderId')}")

        # Opposite side for TP/SL
        exit_side = SIDE_SELL if side.upper() == SIDE_BUY else SIDE_BUY

        logger.info(f"Step 2: Placing Take Profit at {tp_price}")
        tp_order = client.futures_create_order(
            symbol=symbol,
            side=exit_side,
            type=FUTURE_ORDER_TYPE_TAKE_PROFIT_MARKET,
            stopPrice=tp_price,
            closePosition=True
        )
        logger.info(f"TP Order placed! OrderID: {tp_order.get('orderId')}")

        logger.info(f"Step 3: Placing Stop Loss at {sl_price}")
        sl_order = client.futures_create_order(
            symbol=symbol,
            side=exit_side,
            type=FUTURE_ORDER_TYPE_STOP_MARKET,
            stopPrice=sl_price,
            closePosition=True
        )
        logger.info(f"SL Order placed! OrderID: {sl_order.get('orderId')}")

        print(f"Position opened with TP/SL. Entry: {entry_order.get('orderId')}, TP: {tp_order.get('orderId')}, SL: {sl_order.get('orderId')}")
        
    except BinanceAPIException as e:
        logger.error(f"Binance API Error: {e.status_code} - {e.message}")
        print(f"Error: {e.message}")
    except Exception as e:
        logger.error(f"Unexpected error: {str(e)}")
        print(f"Error: {str(e)}")

if __name__ == "__main__":
    if len(sys.argv) < 6:
        print("Usage: python oco.py <SYMBOL> <SIDE> <QUANTITY> <TP_PRICE> <SL_PRICE>")
        sys.exit(1)
        
    symbol = sys.argv[1]
    side = sys.argv[2].upper()
    quantity = sys.argv[3]
    tp_price = sys.argv[4]
    sl_price = sys.argv[5]
    
    place_oco_like_order(symbol, side, quantity, tp_price, sl_price)
