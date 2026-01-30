import os
import logging
from binance.client import Client
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def setup_logger():
    """Sets up the global logger."""
    logger = logging.getLogger("BinanceBot")
    logger.setLevel(logging.INFO)
    
    # Create file handler
    fh = logging.FileHandler("bot.log")
    fh.setLevel(logging.INFO)
    
    # Create console handler
    ch = logging.StreamHandler()
    ch.setLevel(logging.INFO)
    
    # Create formatter and add it to handlers
    formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
    fh.setFormatter(formatter)
    ch.setFormatter(formatter)
    
    # Add handlers to logger
    if not logger.handlers:
        logger.addHandler(fh)
        logger.addHandler(ch)
    
    return logger

def get_binance_client():
    """Initializes and returns a Binance client."""
    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_API_SECRET")
    testnet = os.getenv("USE_TESTNET", "True").lower() == "true"
    
    if not api_key or not api_secret:
        raise ValueError("API Key and Secret must be set in environment variables.")
    
    client = Client(api_key, api_secret, testnet=testnet)
    return client

def validate_input(symbol, quantity, price=None, stop_price=None):
    """
    Basic validation for order inputs.
    In a production bot, this would check against exchange info for stepSize and tickSize.
    """
    if not symbol or not isinstance(symbol, str):
        raise ValueError("Invalid symbol.")
    
    try:
        qty = float(quantity)
        if qty <= 0:
            raise ValueError("Quantity must be positive.")
    except ValueError:
        raise ValueError("Quantity must be a valid number.")

    if price is not None:
        try:
            p = float(price)
            if p <= 0:
                raise ValueError("Price must be positive.")
        except ValueError:
            raise ValueError("Price must be a valid number.")

    if stop_price is not None:
        try:
            sp = float(stop_price)
            if sp <= 0:
                raise ValueError("Stop Price must be positive.")
        except ValueError:
            raise ValueError("Stop Price must be a valid number.")

    return True

def get_fear_and_greed_index():
    """
    Bonus: Fetches the current Fear & Greed Index.
    """
    import requests
    try:
        response = requests.get("https://api.alternative.me/fng/")
        if response.status_code == 200:
            data = response.json()
            value = data['data'][0]['value']
            sentiment = data['data'][0]['value_classification']
            return f"{value} ({sentiment})"
    except Exception as e:
        logger.error(f"Failed to fetch Fear & Greed Index: {e}")
    return "Unknown"

logger = setup_logger()
