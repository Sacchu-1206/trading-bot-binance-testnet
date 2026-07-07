import os

from dotenv import load_dotenv
from binance.client import Client

# Load environment variables
load_dotenv()

API_KEY = os.getenv("API_KEY")
SECRET_KEY = os.getenv("SECRET_KEY")


def get_client():
    """
    Returns Binance Futures Testnet client.
    """

    if not API_KEY or not SECRET_KEY:
        raise ValueError(
            "API_KEY and SECRET_KEY not found in .env file."
        )

    client = Client(API_KEY, SECRET_KEY)

    # Use Binance Futures Testnet
    client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"

    return client