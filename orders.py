from bot.validators import validate_order

def create_order(symbol, side, order_type, quantity, price=None):
    validate_order(side, order_type, quantity, price)

    return {
        "symbol": symbol,
        "side": side,
        "type": order_type,
        "quantity": quantity,
        "price": price
    }