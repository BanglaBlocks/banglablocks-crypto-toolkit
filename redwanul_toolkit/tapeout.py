"""TapeOut / $BEM explainer data and emission-schedule arithmetic.

Facts used here (verified December 2026): TapeOut is a BNB Chain protocol
where NAND and LATCH transistors are arranged into circuits on a canvas;
taping out burns the transistors and mints a Circuit NFT that mines under
Proof of Design. $BEM has a 21,000,000 max supply, initial emission of
about 7,200 BEM/day, and halvings roughly every four years.

This module is educational only. It contains no price data, no predictions,
and no financial advice.
"""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal

from .converter import parse_positive_decimal

__all__ = [
    "MAX_SUPPLY",
    "INITIAL_DAILY_EMISSION",
    "HALVING_YEARS",
    "FLOW",
    "Era",
    "emission_schedule",
    "daily_emission_after_years",
]

MAX_SUPPLY = Decimal("21000000")
INITIAL_DAILY_EMISSION = Decimal("7200")
HALVING_YEARS = 4
DAYS_PER_YEAR = Decimal("365")

#: The TapeOut flow, in order, as shown to beginners.
FLOW: tuple[str, ...] = (
    "Get NAND + LATCH transistors",
    "Design a circuit on the canvas",
    "Simulate and test the design",
    "Tape out: transistors burn, a Circuit NFT is minted",
    "The Circuit NFT mines $BEM under Proof of Design",
)


@dataclass(frozen=True)
class Era:
    """One halving era of the emission schedule."""

    index: int
    start_year: int
    daily_emission: Decimal
    era_total: Decimal
    cumulative: Decimal


def emission_schedule(eras: int = 6) -> list[Era]:
    """Return the first *eras* halving eras of $BEM emission.

    >>> schedule = emission_schedule(2)
    >>> schedule[0].daily_emission, schedule[1].daily_emission
    (Decimal('7200'), Decimal('3600'))
    """
    if eras < 1:
        raise ValueError("eras must be at least 1")
    schedule: list[Era] = []
    cumulative = Decimal("0")
    daily = INITIAL_DAILY_EMISSION
    for index in range(eras):
        era_total = daily * DAYS_PER_YEAR * HALVING_YEARS
        cumulative += era_total
        schedule.append(
            Era(
                index=index,
                start_year=index * HALVING_YEARS,
                daily_emission=daily,
                era_total=era_total,
                cumulative=cumulative,
            )
        )
        daily /= 2
    return schedule


def daily_emission_after_years(years: str | int | float | Decimal) -> Decimal:
    """Daily $BEM emission *years* after launch, applying halvings.

    >>> daily_emission_after_years(0)
    Decimal('7200')
    >>> daily_emission_after_years(4)
    Decimal('3600')
    >>> daily_emission_after_years(9)
    Decimal('1800')
    """
    elapsed = parse_positive_decimal(years, name="years")
    halvings = int(elapsed // HALVING_YEARS)
    return INITIAL_DAILY_EMISSION / (2 ** halvings)
