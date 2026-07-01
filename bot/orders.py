from binance.enums import *

from bot.client import get_client
from bot.logging_config import market_logger, limit_logger


def place_market_order(symbol, side, quantity):

    client = get_client()

    try:

        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type=FUTURE_ORDER_TYPE_MARKET,
            quantity=quantity
        )

        market_logger.info(order)

        return order

    except Exception as e:

        market_logger.error(str(e))

        raise


def place_limit_order(symbol, side, quantity, price):

    client = get_client()

    try:

        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type=FUTURE_ORDER_TYPE_LIMIT,
            quantity=quantity,
            price=price,
            timeInForce="GTC"
        )

        limit_logger.info(order)

        return order

    except Exception as e:

        limit_logger.error(str(e))

        raise