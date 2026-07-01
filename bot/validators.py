def validate_symbol(symbol):

    if symbol == "":
        raise ValueError("Symbol cannot be empty")

    if not symbol.endswith("USDT"):
        raise ValueError("Symbol should end with USDT")


def validate_side(side):

    side = side.upper()

    if side not in ["BUY", "SELL"]:
        raise ValueError("Invalid Side")


def validate_order_type(order_type):

    order_type = order_type.upper()

    if order_type not in ["MARKET", "LIMIT"]:
        raise ValueError("Invalid Order Type")


def validate_quantity(quantity):

    if quantity <= 0:
        raise ValueError("Quantity should be greater than zero")


def validate_price(price):

    if price <= 0:
        raise ValueError("Price should be greater than zero")