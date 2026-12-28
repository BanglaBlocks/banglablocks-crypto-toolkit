"""Command-line interface for the Redwanul Crypto Beginner Toolkit.

Examples:
    python -m redwanul_toolkit convert 0.0063 466
    python -m redwanul_toolkit glossary seed
    python -m redwanul_toolkit glossary --category tapeout
    python -m redwanul_toolkit scam-check "Send 10 USDT, get 100 back in 1 hour!"
    python -m redwanul_toolkit link-check "http://binance-login-verify.xyz/claim"
    python -m redwanul_toolkit tapeout
    python -m redwanul_toolkit tapeout --years 9
"""

from __future__ import annotations

import argparse
import sys
from collections.abc import Sequence

from . import __version__
from .circuit import LATCH_EXPLANATION, nand_truth_table
from .converter import apply_fee, convert, convert_reverse, format_usdt
from .glossary import categories, search
from .linkcheck import check_link, link_risk_score
from .quiz import make_quiz
from .scam import CHECKLIST, check_offer, risk_level, risk_score
from .tapeout import (
    FLOW,
    HALVING_YEARS,
    INITIAL_DAILY_EMISSION,
    MAX_SUPPLY,
    daily_emission_after_years,
    emission_schedule,
)


def _cmd_convert(args: argparse.Namespace) -> int:
    try:
        if args.reverse:
            coins = convert_reverse(args.amount, args.price)
            if args.fee:
                coins = apply_fee(coins, args.fee)
            print(f"{args.amount} USDT at {args.price} USDT/coin = {coins:.8f} coin"
                  + (f" (after {args.fee}% fee)" if args.fee else ""))
            return 0
        value = convert(args.amount, args.price)
        if args.fee:
            value = apply_fee(value, args.fee)
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2
    print(f"{args.amount} coin at {args.price} USDT = {format_usdt(value)}"
          + (f" (after {args.fee}% fee)" if args.fee else ""))
    return 0


def _cmd_glossary(args: argparse.Namespace) -> int:
    terms = search(args.query or "", category=args.category)
    if not terms:
        print("No matching term found. Try: python -m redwanul_toolkit glossary")
        return 1
    for term in terms:
        print(f"{term.name} [{term.category}]")
        print(f"  EN: {term.english}")
        print(f"  BN: {term.bangla}")
        print(f"  ZH: {term.chinese}")
    return 0


def _cmd_scam_check(args: argparse.Namespace) -> int:
    flags = check_offer(args.text)
    if flags:
        print(f"WARNING: {len(flags)} red flag(s) found:")
        for flag in flags:
            print(f"  - {flag.name}: {flag.explanation}")
        print("Do not send money or connect your wallet until you verify independently.")
        score = risk_score(args.text)
        print(f"Risk score: {score}/100 ({risk_level(score)}) - a teaching score, "
              "not a safety guarantee.")
    else:
        print("No known red flags found. That is not a guarantee of safety.")
    print("\nAlways run the manual checklist:")
    for item in CHECKLIST:
        print(f"  [ ] {item}")
    return 0


def _cmd_link_check(args: argparse.Namespace) -> int:
    try:
        flags = check_link(args.url)
        score = link_risk_score(args.url)
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2
    if flags:
        print(f"WARNING: {len(flags)} warning sign(s) in this link:")
        for flag in flags:
            print(f"  - {flag.name}")
            print(f"    EN: {flag.explanation}")
            print(f"    BN: {flag.bangla}")
            print(f"    ZH: {flag.chinese}")
        print("Do not connect your wallet or type a password on this site "
              "until you verify the address letter by letter.")
    else:
        print("No known warning signs in this address. "
              "That is not a guarantee of safety.")
    print(f"Risk score: {score}/100 ({risk_level(score)}) - a teaching "
          "score, not a safety guarantee.")
    print("Safest habit: type the official address yourself instead of "
          "following links from messages.")
    return 0


def _cmd_tapeout(args: argparse.Namespace) -> int:
    print("TapeOut in 5 steps (Proof of Design mining on BNB Chain):")
    for step, text in enumerate(FLOW, start=1):
        print(f"  {step}. {text}")
    print(
        f"\n$BEM: {MAX_SUPPLY:,.0f} max supply, "
        f"~{INITIAL_DAILY_EMISSION:,.0f}/day at first, "
        f"halving roughly every {HALVING_YEARS} years."
    )
    if args.years is not None:
        try:
            daily = daily_emission_after_years(args.years)
        except ValueError as exc:
            print(f"Error: {exc}", file=sys.stderr)
            return 2
        print(f"Daily emission after {args.years} year(s): ~{daily:,.0f} $BEM/day")
    print("\nApproximate emission schedule:")
    print(f"  {'Era':<5}{'Starts':<10}{'Per day':>10}{'Cumulative':>16}")
    for era in emission_schedule(6):
        print(
            f"  {era.index:<5}year {era.start_year:<5}"
            f"{era.daily_emission:>10,.0f}{era.cumulative:>16,.0f}"
        )
    print("\nEducation only - not financial advice. Verify at official sources.")
    return 0


def _cmd_quiz(args: argparse.Namespace) -> int:
    try:
        questions = make_quiz(args.count, seed=args.seed, category=args.category)
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2
    for number, question in enumerate(questions, start=1):
        print(f"Q{number}. {question.prompt}")
        for index, option in enumerate(question.options):
            print(f"  {chr(65 + index)}. {option}")
        if args.answers:
            print(f"  Answer: {chr(65 + question.answer_index)} ({question.term_name})")
    if not args.answers:
        print("\nRe-run with --answers to check yourself, or share the seed "
              f"({args.seed}) so a friend gets the same quiz.")
    return 0


def _cmd_circuit(args: argparse.Namespace) -> int:
    print("NAND truth table (output is 0 only when both inputs are 1):")
    print("  A  B  | NAND")
    for a, b, out in nand_truth_table():
        print(f"  {a}  {b}  |  {out}")
    print("\nNAND alone can build every other logic gate - that is why "
          "TapeOut designs start with it.")
    print("\nThe LATCH (one bit of memory):")
    for line in LATCH_EXPLANATION:
        print(f"  - {line}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="redwanul-toolkit",
        description="Free crypto beginner toolkit: glossary (EN/BN/ZH), scam and "
                    "link checkers, "
                    "coin converter, and a TapeOut / $BEM explainer.",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    sub = parser.add_subparsers(dest="command", required=True)

    p_convert = sub.add_parser("convert", help="convert a coin amount to USDT value")
    p_convert.add_argument("amount", help="number of coins, e.g. 0.0063")
    p_convert.add_argument("price", help="price of one coin in USDT, e.g. 466")
    p_convert.add_argument("--reverse", action="store_true",
                           help="treat amount as USDT and show how many coins it buys")
    p_convert.add_argument("--fee", help="deduct this percentage fee, e.g. 0.1")
    p_convert.set_defaults(func=_cmd_convert)

    p_glossary = sub.add_parser("glossary", help="look up a crypto term (EN + Bangla + 中文)")
    p_glossary.add_argument("query", nargs="?", help="word to search for, e.g. seed")
    p_glossary.add_argument("--category", choices=categories(), help="filter by category")
    p_glossary.set_defaults(func=_cmd_glossary)

    p_scam = sub.add_parser("scam-check", help="check an offer's text for scam red flags")
    p_scam.add_argument("text", help="the offer text, in quotes")
    p_scam.set_defaults(func=_cmd_scam_check)

    p_link = sub.add_parser(
        "link-check", help="check a link's address for scam warning signs (offline)")
    p_link.add_argument("url", help="the link to inspect, in quotes")
    p_link.set_defaults(func=_cmd_link_check)

    p_tapeout = sub.add_parser("tapeout", help="explain TapeOut / $BEM and its emission")
    p_tapeout.add_argument("--years", help="show daily emission after this many years")
    p_tapeout.set_defaults(func=_cmd_tapeout)

    p_quiz = sub.add_parser("quiz", help="beginner quiz generated from the glossary")
    p_quiz.add_argument("--count", type=int, default=5, help="number of questions")
    p_quiz.add_argument("--seed", type=int, default=42,
                        help="same seed = same quiz (share with friends)")
    p_quiz.add_argument("--category", choices=categories(), help="filter by category")
    p_quiz.add_argument("--answers", action="store_true", help="show the answers")
    p_quiz.set_defaults(func=_cmd_quiz)

    p_circuit = sub.add_parser("circuit", help="NAND truth table + LATCH basics")
    p_circuit.set_defaults(func=_cmd_circuit)

    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
