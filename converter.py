"""Tiny coin-to-USDT converter for crypto beginners.

Usage:
    python3 converter.py <amount> <price_in_usdt>
Example:
    python3 converter.py 0.0063 466
"""

import sys


def convert(amount: float, price_usdt: float) -> float:
    return amount * price_usdt


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print(__doc__)
        raise SystemExit(1)
    amount = float(sys.argv[1])
    price = float(sys.argv[2])
    print(f"{amount} coin at {price} USDT = {convert(amount, price):.2f} USDT")