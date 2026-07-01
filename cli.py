import argparse

from bot.orders import place_market_order, place_limit_order
from bot.validators import *

parser = argparse.ArgumentParser(
    description="Binance Futures Testnet Trading Bot"
)

parser.add_argument("--symbol", required=True)
parser.add_argument("--side", required=True)
parser.add_argument("--type", required=True)
parser.add_argument("--quantity", required=True, type=float)
parser.add_argument("--price", type=float)

args = parser.parse_args()

try:

    symbol = args.symbol.upper()
    side = args.side.upper()
    order_type = args.type.upper()
    quantity = args.quantity

    validate_symbol(symbol)
    validate_side(side)
    validate_order_type(order_type)
    validate_quantity(quantity)

    if order_type == "MARKET":

        order = place_market_order(
            symbol,
            side,
            quantity
        )

    else:

        if args.price is None:
            raise ValueError("Price is required for LIMIT order")

        validate_price(args.price)

        order = place_limit_order(
            symbol,
            side,
            quantity,
            args.price
        )

    print("\n========== ORDER SUCCESS ==========")
    print(f"Order ID : {order['orderId']}")
    print(f"Status   : {order['status']}")
    print(f"Symbol   : {order['symbol']}")
    print(f"Side     : {order['side']}")
    print(f"Type     : {order['type']}")
    print("===================================")

except Exception as e:
    print(f"\nError : {e}")