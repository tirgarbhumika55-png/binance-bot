import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils import get_binance_client, logger
from binance.enums import *
from binance.exceptions import BinanceAPIException

def execute_grid(symbol, quantity_per_grid, low_price, high_price, num_grids):
    """
    Executes a simple static Grid Strategy.
    Places Limit Buy orders below current price and Limit Sell orders above.
    """
    from utils import validate_input
    try:
        validate_input(symbol, quantity_per_grid)
        validate_input(symbol, quantity_per_grid, price=low_price)
        validate_input(symbol, quantity_per_grid, price=high_price)
        
        client = get_binance_client()
        low_price = float(low_price)
        high_price = float(high_price)
        num_grids = int(num_grids)
        
        price_step = (high_price - low_price) / (num_grids - 1)
        grid_prices = [round(low_price + i * price_step, 2) for i in range(num_grids)]
        
        logger.info(f"Setting up Grid for {symbol}: {num_grids} levels from {low_price} to {high_price}")
        
        orders = []
        for price in grid_prices:
            side = SIDE_BUY 
            logger.info(f"Placing grid order at {price}")
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type=ORDER_TYPE_LIMIT,
                timeInForce=TIME_IN_FORCE_GTC,
                quantity=quantity_per_grid,
                price=str(price)
            )
            orders.append(order)
            logger.info(f"Grid order at {price} successful! ID: {order.get('orderId')}")

        print(f"Grid setup complete with {len(orders)} orders.")
        
    except BinanceAPIException as e:
        logger.error(f"Grid Strategy Error: {e.message}")
        print(f"Error: {e.message}")
    except Exception as e:
        logger.error(f"Unexpected error: {str(e)}")
        print(f"Error: {str(e)}")

if __name__ == "__main__":
    if len(sys.argv) < 6:
        print("Usage: python grid_strategy.py <SYMBOL> <QTY_PER_GRID> <LOW_PRICE> <HIGH_PRICE> <NUM_GRIDS>")
        sys.exit(1)
        
    symbol = sys.argv[1]
    qty = sys.argv[2]
    low = sys.argv[3]
    high = sys.argv[4]
    grids = sys.argv[5]
    
    execute_grid(symbol, qty, low, high, grids)
