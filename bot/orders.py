from binance.exceptions import BinanceAPIException, BinanceRequestException

from bot.client import get_client
from bot.logging_config import logger


def place_order(symbol, side, order_type, quantity, price=None):
    """
    Place a MARKET or LIMIT order on Binance Futures Testnet.
    """

    client = get_client()

    try:
        logger.info(
            f"Request => Symbol: {symbol}, Side: {side}, "
            f"Type: {order_type}, Qty: {quantity}, Price: {price}"
        )

        if order_type == "MARKET":

            response = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity,
            )
            response = client.futures_get_order(
                 symbol=symbol,
                 orderId=response["orderId"]
            )

        else:

            response = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                quantity=quantity,
                price=price,
                timeInForce="GTC",
            )
            response = client.futures_get_order(
                symbol=symbol,
                orderId=response["orderId"]
            )

        logger.info(f"Response => {response}")

        return response

    except BinanceAPIException as e:
        logger.error(f"Binance API Error: {e}")
        raise

    except BinanceRequestException as e:
        logger.error(f"Network Error: {e}")
        raise

    except Exception as e:
        logger.error(f"Unexpected Error: {e}")
        raise