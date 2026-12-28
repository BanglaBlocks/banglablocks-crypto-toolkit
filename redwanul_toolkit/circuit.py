"""Circuit-design basics for beginners: NAND logic and the SR latch.

TapeOut asks beginners to design circuits from NAND and LATCH blocks, so
this module teaches what those blocks actually do, with truth tables you
can verify by hand. No electronics background needed.

The key idea: NAND alone can build every other logic gate (it is
"functionally complete"), and a latch is how a circuit remembers one bit.
"""

from __future__ import annotations

__all__ = ["nand", "nand_truth_table", "sr_latch", "LATCH_EXPLANATION"]


def _bit(value: int, *, name: str) -> int:
    if value not in (0, 1):
        raise ValueError(f"{name} must be 0 or 1, got {value!r}")
    return value


def nand(a: int, b: int) -> int:
    """Return the NAND of two bits: 0 only when both inputs are 1.

    >>> [nand(a, b) for a in (0, 1) for b in (0, 1)]
    [1, 1, 1, 0]
    """
    return 0 if (_bit(a, name="a") and _bit(b, name="b")) else 1


def nand_truth_table() -> list[tuple[int, int, int]]:
    """Return ``(a, b, nand(a, b))`` rows for every input combination.

    >>> nand_truth_table()
    [(0, 0, 1), (0, 1, 1), (1, 0, 1), (1, 1, 0)]
    """
    return [(a, b, nand(a, b)) for a in (0, 1) for b in (0, 1)]


def sr_latch(set_: int, reset: int, previous: int) -> int:
    """Return the next state of a simple SR latch (one bit of memory).

    ``set_=1`` stores 1, ``reset=1`` stores 0, both 0 keeps the previous
    bit (that is the memory), and both 1 is forbidden in a basic latch.

    >>> sr_latch(1, 0, 0), sr_latch(0, 0, 1), sr_latch(0, 1, 1)
    (1, 1, 0)
    """
    _bit(set_, name="set")
    _bit(reset, name="reset")
    _bit(previous, name="previous")
    if set_ and reset:
        raise ValueError("set and reset cannot both be 1 in a basic SR latch")
    if set_:
        return 1
    if reset:
        return 0
    return previous


LATCH_EXPLANATION: tuple[str, ...] = (
    "A latch remembers one bit: 0 or 1.",
    "SET=1 stores 1. RESET=1 stores 0.",
    "SET=0 and RESET=0 keeps the previous bit - that is the memory.",
    "Many latches together become registers and memory in a circuit.",
    "On TapeOut, NAND gates do the thinking and LATCHes do the remembering.",
)
