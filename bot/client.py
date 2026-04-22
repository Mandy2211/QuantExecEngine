import os
from dotenv import load_dotenv
from binance.client import Client
from bot.logging_config import setup_logging

# Load environment variables from .env file
load_dotenv()

# Set up logging
logger = setup_logging()

def get_binance_client() -> Client:
    """
    Create and return a Binance Futures Testnet client.
    The testnet=True parameter tells python-binance to use the testnet base URL.
    """
    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_API_SECRET")

    if not api_key or not api_secret:
        raise ValueError("API keys not found. Please set them in the .env file.")

    logger.info("Initializing Binance Futures Testnet client")
    client = Client(api_key, api_secret, testnet=True)
    
    # Quick test to ensure connection works
    try:
        client.futures_account()
        logger.info("Successfully connected to Binance Futures Testnet")
    except Exception as e:
        logger.error(f"Failed to connect to Binance: {e}")
        raise

    return client