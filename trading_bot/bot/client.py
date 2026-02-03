from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceRequestException
import os

TESTNET_URL = "https://testnet.binancefuture.com"

class BinanceFuturesClient:
    def __init__(self):
        api_key = os.getenv("BINANCE_API_KEY")
        api_secret = os.getenv("BINANCE_API_SECRET")

        if not api_key or not api_secret:
            raise ValueError("API credentials not found in environment variables")

        self.client = Client(api_key, api_secret)
        self.client.FUTURES_URL = TESTNET_URL

    def place_order(self, **kwargs):
        try:
            return self.client.futures_create_order(**kwargs)
        except BinanceAPIException as e:
            raise RuntimeError(f"Binance API error: {e.message}")
        except BinanceRequestException as e:
            raise RuntimeError(f"Request error: {str(e)}")
