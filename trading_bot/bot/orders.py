from .validators import *
from .logging_config import setup_logger

logger = setup_logger("orders", "orders.log")

def create_order(client, symbol, side, order_type, quantity, price=None):
    validate_side(side)
    validate_order_type(order_type)
    validate_quantity(quantity)
    validate_price(price, order_type)

    order_data = {
        "symbol": symbol,
        "side": side,
        "type": order_type,
        "quantity": quantity,
    }

    if order_type == "LIMIT":
        order_data["price"] = price
        order_data["timeInForce"] = "GTC"

    logger.info(f"Placing order: {order_data}")

    response = client.place_order(**order_data)

    logger.info(f"Order response: {response}")
    return response
