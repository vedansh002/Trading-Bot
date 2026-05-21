# bot/client.py
import os
from binance.client import Client
from loguru import logger
from dotenv import load_dotenv

def get_binance_client() -> Client:
    load_dotenv()
    #returns the Binance client 
    api_key = os.getenv("BINANCE_TESTNET_API_KEY")
    api_secret = os.getenv("BINANCE_TESTNET_SECRET")
    
    if not api_key or not api_secret:
        logger.error("API keys missing from environment variables.")
        raise ValueError("Please set BINANCE_TESTNET_API_KEY and BINANCE_TESTNET_SECRET.")

    logger.info("Initializing Binance Futures Testnet client...")
    client = Client(api_key, api_secret, testnet=True)
    
    return client