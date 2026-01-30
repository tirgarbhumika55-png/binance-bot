import sys
import os
import time
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils import get_binance_client, logger
from binance.enums import *
from binance.exceptions import BinanceAPIException

def execute_twap(symbol, side, total_quantity, total_time_seconds, num_chunks):
    """
    Executes a TWAP strategy by splitting a large order into smaller market orders.
    """
    from utils import validate_input
    try:
        validate_input(symbol, total_quantity)
        logger.info(f"Starting TWAP: {side} {total_quantity} {symbol} over {total_time_seconds}s in {num_chunks} chunks.")
        
        chunk_quantity = round(float(total_quantity) / num_chunks, 6)
        interval = total_time_seconds / num_chunks
        client = get_binance_client()

        for i in range(num_chunks):
            try:
                logger.info(f"TWAP Chunk {i+1}/{num_chunks}: Placing MARKET order for {chunk_quantity} {symbol}")
                order = client.futures_create_order(
                    symbol=symbol,
                    side=side.upper(),
                    type=ORDER_TYPE_MARKET,
                    quantity=chunk_quantity
                )
                logger.info(f"Chunk {i+1} successful! OrderID: {order.get('orderId')}")
                
                if i < num_chunks - 1:
                    logger.info(f"Waiting {interval} seconds for next chunk...")
                    time.sleep(interval)
                    
            except BinanceAPIException as e:
                logger.error(f"TWAP Error on chunk {i+1}: {e.message}")
            except Exception as e:
                logger.error(f"Unexpected error: {str(e)}")
                break

        logger.info("TWAP execution completed.")
        print("TWAP Completed.")
    except Exception as e:
        logger.error(f"TWAP Strategy Error: {str(e)}")
        print(f"Error: {str(e)}")

if __name__ == "__main__":
    if len(sys.argv) < 6:
        print("Usage: python twap.py <SYMBOL> <SIDE> <TOTAL_QTY> <TOTAL_TIME_SEC> <CHUNKS>")
        sys.exit(1)
        
    symbol = sys.argv[1]
    side = sys.argv[2]
    total_qty = sys.argv[3]
    total_time = int(sys.argv[4])
    chunks = int(sys.argv[5])
    
    execute_twap(symbol, side, total_qty, total_time, chunks)
