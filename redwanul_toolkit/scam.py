"""Scam-offer checker: flag the classic warning signs in any crypto offer.

This is a teaching tool, not a guarantee. It scans the text of an offer for
known red-flag phrases (guaranteed profit, urgency, seed-phrase requests,
send-to-receive schemes) and explains each flag in plain language. A clean
result means "no known red flags found", never "this is safe".
"""

from __future__ import annotations

from dataclasses import dataclass

__all__ = ["Flag", "check_offer", "risk_score", "risk_level", "CHECKLIST"]


@dataclass(frozen=True)
class Flag:
    """One red flag found in an offer."""

    name: str
    explanation: str
    severity: int = 20  # 0-100 teaching score, not a safety guarantee


_RULES: tuple[tuple[str, tuple[str, ...], str, int], ...] = (
    (
        "Guaranteed profit",
        ("guaranteed profit", "guaranteed return", "100% profit", "double your",
         "risk-free", "risk free", "নিশ্চিত লাভ", "ডাবল"),
        "No honest investment can guarantee profit. This promise is the #1 scam sign.",
        35,
    ),
    (
        "Urgency pressure",
        ("act now", "only today", "limited time", "in 1 hour", "within an hour",
         "hurry", "last chance", "এখনই", "আজকেই"),
        "Scammers rush you so you cannot stop and verify.",
        15,
    ),
    (
        "Seed phrase / private key request",
        ("seed phrase", "private key", "recovery phrase", "mnemonic"),
        "No legitimate service ever needs your seed phrase or private key. Never share them.",
        50,
    ),
    (
        "Send-to-receive scheme",
        ("send 10", "send usdt", "send bnb", "send eth", "send btc",
         "send and receive", "পাঠালে পাবেন", "পাঠাও"),
        "Sending crypto to 'receive more back' is a classic theft pattern.",
        40,
    ),
    (
        "Wallet connect pressure",
        ("connect your wallet to claim", "connect wallet to receive", "claim your reward now"),
        "Fake claim sites drain wallets. Only connect on the project's official site, typed by you.",
        30,
    ),
    (
        "Fake support / admin DM",
        ("admin will dm", "support team will message", "dm me to claim",
         "message me for your reward", "official admin"),
        "Real teams rarely DM you first with rewards. Impersonators do.",
        25,
    ),
    (
        "Unlock fee / tax to withdraw",
        ("pay the tax to withdraw", "unlock fee", "activation fee",
         "pay gas to receive your", "withdrawal fee first"),
        "Asking you to pay before you can 'withdraw winnings' is a classic trap.",
        35,
    ),
    (
        "Celebrity giveaway impersonation",
        ("elon giveaway", "official giveaway event", "double your crypto event"),
        "Fake celebrity giveaways steal coins sent to them.",
        30,
    ),
    (
        "Free airdrop claim pressure",
        ("free airdrop claim", "claim free tokens", "you have been selected"),
        "Unsolicited 'free' claims usually lead to wallet-draining sites.",
        20,
    ),
)

#: Manual checks a human should always run, printed by the CLI.
CHECKLIST: tuple[str, ...] = (
    "Is it from the project's official account and official website?",
    "Is the website address exactly correct, letter by letter?",
    "Are the reward rules written clearly, with dates and conditions?",
    "Can you verify the token contract address from an official source?",
    "Does it promise guaranteed profit? If yes, walk away.",
    "Does it ask for your seed phrase or private key? Never share them.",
    "Does it pressure you to act in minutes? Stop and verify first.",
)


def check_offer(text: str) -> list[Flag]:
    """Return the red flags found in *text* (empty list if none are known).

    >>> [f.name for f in check_offer("Send 10 USDT, get 100 back in 1 hour!")]
    ['Send-to-receive scheme', 'Urgency pressure']
    >>> check_offer("Read our documentation to learn how the protocol works.")
    []
    """
    haystack = text.lower()
    flags = [
        Flag(name=name, explanation=explanation, severity=severity)
        for name, phrases, explanation, severity in _RULES
        if any(phrase in haystack for phrase in phrases)
    ]
    return sorted(flags, key=lambda flag: flag.name)


def risk_score(text: str) -> int:
    """Teaching risk score 0-100 from the flags in *text* (capped at 100).

    A low score never means "safe" - it only means few known patterns matched.

    >>> risk_score("Read the documentation and verify the contract address.")
    0
    >>> risk_score("Send 10 USDT, get 100 back in 1 hour!") >= 50
    True
    """
    return min(100, sum(flag.severity for flag in check_offer(text)))


def risk_level(score: int) -> str:
    """Plain-language label for a :func:`risk_score`.

    >>> risk_level(0), risk_level(30), risk_level(80)
    ('no known flags', 'caution', 'high risk')
    """
    if score <= 0:
        return "no known flags"
    if score < 50:
        return "caution"
    return "high risk"
