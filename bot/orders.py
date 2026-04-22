import logging
from typing import Optional
from binance.client import Client
from binance.exceptions import BinanceAPIException
from bot.validators import validate_order_input

logger = logging.getLogger(__name__)

def place_order(client: Client, symbol: str, side: str, order_type: str,
                quantity: float, price: Optional[float] = None, stop_price: Optional[float] = None):
  
    validate_order_input(
        symbol,
        side,
        order_type,
        quantity,
        price if price is not None else 0.0,
        stop_price if stop_price is not None else 0.0
    )

    side = side.upper()
    order_type = order_type.upper()

    log_msg = f"Placing {order_type} order: {side} {quantity} {symbol}"
    if price:
        log_msg += f" at {price}"
    if stop_price:
        log_msg += f" stop {stop_price}"
    logger.info(log_msg)

    try:
        if order_type == "MARKET":
            response = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity
            )
        elif order_type == "LIMIT":
            response = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                quantity=quantity,
                price=price,
                timeInForce="GTC"
            )
        elif order_type == "STOP_LIMIT":
            response = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="STOP",
                quantity=quantity,
                price=price,
                stopPrice=stop_price,
                timeInForce="GTC"
            )
        else:
            raise ValueError(f"Unsupported order type: {order_type}")

        
        if not isinstance(response, dict):
            raise ValueError(f"Unexpected API response: {response}")

        if "orderId" in response:
            logger.info(f"Order placed successfully. Order ID: {response['orderId']}")
        elif "algoId" in response:
            logger.info(f"Algo order placed successfully. Algo ID: {response['algoId']}")
        else:
            # Genuine error response
            code = response.get("code", "unknown")
            msg = response.get("msg", str(response))
            raise ValueError(f"API error (code {code}): {msg}")

        return response

    except BinanceAPIException as e:
        logger.error(f"Binance API error: {e}")
        raise
    except Exception as e:
        logger.error(f"Unexpected error: {e}")
        raise