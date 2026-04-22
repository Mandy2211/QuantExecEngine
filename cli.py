#!/usr/bin/env python3
import argparse
import logging
import sys
from bot.client import get_binance_client
from bot.orders import place_order

logger = logging.getLogger(__name__)

def parse_arguments():
    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Trading Bot - Place Market, Limit or Stop-Limit Orders"
    )
    parser.add_argument("--symbol", required=True, help="Trading pair (e.g., BTCUSDT)")
    parser.add_argument("--side", required=True, choices=["BUY", "SELL"], help="Order side")
    parser.add_argument("--order-type", required=True, choices=["MARKET", "LIMIT", "STOP_LIMIT"],
                        help="Order type")
    parser.add_argument("--quantity", required=True, type=float, help="Order quantity")
    parser.add_argument("--price", type=float, help="Limit price (required for LIMIT and STOP_LIMIT orders)")
    parser.add_argument("--stop-price", type=float, help="Stop price (required for STOP_LIMIT orders)")

    return parser.parse_args()

def print_order_summary(args, response):
    is_algo = "algoId" in response and "orderId" not in response

    print("\n" + "=" * 50)
    print("ORDER EXECUTION RESULT")
    print("=" * 50)

    if is_algo:
        print(f"Algo ID:      {response['algoId']}")
        print(f"Algo Type:    {response.get('algoType', 'N/A')}")
        print(f"Symbol:       {response['symbol']}")
        print(f"Side:         {response['side']}")
        print(f"Type:         {response['orderType']}")
        print(f"Trigger Price:{response.get('triggerPrice', args.stop_price)}")
        print(f"Limit Price:  {response.get('price', args.price)}")
        print(f"Status:       {response.get('algoStatus', 'N/A')}")
        print(f"Quantity:     {response['quantity']}")
    else:
        print(f"Order ID:     {response['orderId']}")
        print(f"Symbol:       {response['symbol']}")
        print(f"Side:         {response['side']}")
        print(f"Type:         {response['type']}")
        if args.order_type.upper() == "STOP_LIMIT":
            print(f"Stop Price:   {args.stop_price}")
        print(f"Status:       {response['status']}")
        print(f"Quantity:     {response['origQty']}")
        print(f"Executed Qty: {response.get('executedQty', 'N/A')}")

        avg_price = response.get('avgPrice')
        if avg_price and avg_price != '0.0':
            print(f"Avg Price:    {avg_price}")

    print("=" * 50)
    print("Order placed successfully!\n")

def main():
    args = parse_arguments()

    # Extra validation for LIMIT and STOP_LIMIT orders
    if args.order_type.upper() in ["LIMIT", "STOP_LIMIT"] and args.price is None:
        logger.error("--price is required for LIMIT and STOP_LIMIT orders")
        sys.exit(1)

    if args.order_type.upper() == "STOP_LIMIT" and args.stop_price is None:
        logger.error("--stop-price is required for STOP_LIMIT orders")
        sys.exit(1)



    try:
        client = get_binance_client()
        order_kwargs = dict(
            symbol=args.symbol,
            side=args.side,
            order_type=args.order_type,
            quantity=args.quantity,
            price=args.price
        )
        if args.order_type.upper() == "STOP_LIMIT":
            order_kwargs["stop_price"] = args.stop_price
        response = place_order(client, **order_kwargs)
        print_order_summary(args, response)

    except ValueError as e:
        logger.error(f"Input validation error: {e}")
        sys.exit(1)
    except Exception as e:
        logger.error(f"Order failed: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()