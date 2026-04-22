def validate_order_input(symbol: str, side: str, order_type: str,
                         quantity: float, price: float = 0.0,
                         stop_price: float = 0.0):
    
    if not symbol or not isinstance(symbol, str):
        raise ValueError("Symbol must be a non-empty string (e.g., BTCUSDT)")

    # Side must be BUY or SELL
    if side.upper() not in ["BUY", "SELL"]:
        raise ValueError("Side must be 'BUY' or 'SELL'")

    # Order type must be MARKET, LIMIT, or STOP_LIMIT
    if order_type.upper() not in ["MARKET", "LIMIT", "STOP_LIMIT"]:
        raise ValueError("Order type must be 'MARKET', 'LIMIT', or 'STOP_LIMIT'")

    # Quantity must be positive
    if quantity <= 0:
        raise ValueError("Quantity must be greater than 0")


    # Price is required for LIMIT and STOP_LIMIT orders
    if order_type.upper() in ["LIMIT", "STOP_LIMIT"]:
        if price == 0.0:
            raise ValueError("Price is required for LIMIT and STOP_LIMIT orders")
        if price <= 0:
            raise ValueError("Price must be greater than 0")


    # Stop price is required for STOP_LIMIT orders
    if order_type.upper() == "STOP_LIMIT":
        if stop_price == 0.0:
            raise ValueError("Stop price is required for STOP_LIMIT orders")
        if stop_price <= 0:
            raise ValueError("Stop price must be greater than 0")

        if side.upper() == "BUY" and stop_price >= price:
            raise ValueError(
                f"For a BUY STOP_LIMIT, stop price ({stop_price}) must be less than "
                f"limit price ({price}). The order triggers when price rises to stop_price, "
                "then buys at up to limit price."
            )
        if side.upper() == "SELL" and stop_price <= price:
            raise ValueError(
                f"For a SELL STOP_LIMIT, stop price ({stop_price}) must be greater than "
                f"limit price ({price}). The order triggers when price falls to stop_price, "
                "then sells at limit price or better."
            )

    return True