VALID_SIDES = ["BUY", "SELL"]
VALID_ORDER_TYPES = ["MARKET", "LIMIT"]


def validate_side(side):
    side = side.upper()

    if side not in VALID_SIDES:
        raise ValueError(
            f"Invalid side '{side}'. Allowed values: {', '.join(VALID_SIDES)}"
        )

    return side


def validate_order_type(order_type):
    order_type = order_type.upper()

    if order_type not in VALID_ORDER_TYPES:
        raise ValueError(
            f"Invalid order type '{order_type}'. Allowed values: {', '.join(VALID_ORDER_TYPES)}"
        )

    return order_type


def validate_quantity(quantity):
    try:
        quantity = float(quantity)
    except ValueError:
        raise ValueError("Quantity must be a number.")

    if quantity <= 0:
        raise ValueError("Quantity must be greater than 0.")

    return quantity


def validate_price(price, order_type):
    if order_type.upper() == "LIMIT":

        if price is None:
            raise ValueError("Price is required for LIMIT orders.")

        try:
            price = float(price)
        except ValueError:
            raise ValueError("Price must be a number.")

        if price <= 0:
            raise ValueError("Price must be greater than 0.")

        return price

    return None