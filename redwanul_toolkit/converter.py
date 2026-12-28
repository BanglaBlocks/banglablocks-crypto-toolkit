"""Coin value converter with input validation.

The converter is deliberately offline: the user supplies the price, so the
tool never pretends to know a live market price and never gives financial
advice. It only does arithmetic, carefully.
"""

from __future__ import annotations

from decimal import Decimal, InvalidOperation

__all__ = ["convert", "convert_reverse", "apply_fee", "format_usdt", "parse_positive_decimal"]


def parse_positive_decimal(value: str | int | float | Decimal, *, name: str) -> Decimal:
    """Parse *value* as a finite, non-negative :class:`Decimal`.

    Raises:
        ValueError: if the value is not a number, is negative, or is not finite.
    """
    try:
        number = Decimal(str(value))
    except (InvalidOperation, ValueError) as exc:
        raise ValueError(f"{name} must be a number, got {value!r}") from exc
    if not number.is_finite():
        raise ValueError(f"{name} must be a finite number, got {value!r}")
    if number < 0:
        raise ValueError(f"{name} must not be negative, got {value!r}")
    return number


def convert(amount: str | int | float | Decimal, price_usdt: str | int | float | Decimal) -> Decimal:
    """Return the USDT value of *amount* coins at *price_usdt* each.

    >>> convert("0.0063", "466")
    Decimal('2.9358')
    >>> convert(2, 50)
    Decimal('100')
    """
    coins = parse_positive_decimal(amount, name="amount")
    price = parse_positive_decimal(price_usdt, name="price")
    return coins * price


def format_usdt(value: Decimal) -> str:
    """Format a Decimal as a USDT amount with two decimal places.

    >>> format_usdt(Decimal("2.9358"))
    '2.94 USDT'
    """
    return f"{value:,.2f} USDT"


def convert_reverse(usdt: str | int | float | Decimal,
                    price_usdt: str | int | float | Decimal) -> Decimal:
    """Return how many coins *usdt* buys at *price_usdt* each.

    >>> convert_reverse("100", "50")
    Decimal('2')
    """
    money = parse_positive_decimal(usdt, name="usdt")
    price = parse_positive_decimal(price_usdt, name="price")
    if price == 0:
        raise ValueError("price must be greater than zero for reverse conversion")
    return money / price


def apply_fee(value: Decimal, fee_percent: str | int | float | Decimal) -> Decimal:
    """Return *value* after deducting a *fee_percent* percentage fee.

    >>> apply_fee(Decimal("100"), "1")
    Decimal('99')
    """
    fee = parse_positive_decimal(fee_percent, name="fee")
    if fee > 100:
        raise ValueError("fee must not exceed 100 percent")
    return value * (Decimal("100") - fee) / Decimal("100")
