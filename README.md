<h1 align="center">Redwanul Crypto Beginner Toolkit</h1>

<p align="center"><strong>Crypto, explained simply &mdash; in English, বাংলা and 中文, with a language switcher.</strong></p>

<p align="center">By <a href="https://x.com/RedwanulWeb3"><strong>Redwanul (@RedwanulWeb3)</strong></a> &mdash; free and open source.</p>

<p align="center">
  <a href="https://github.com/BanglaBlocks/redwanul-crypto-toolkit/actions/workflows/tests.yml"><img src="https://github.com/BanglaBlocks/redwanul-crypto-toolkit/actions/workflows/tests.yml/badge.svg" alt="tests"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-yellow.svg" alt="License: MIT"></a>
  <a href="pyproject.toml"><img src="https://img.shields.io/badge/python-3.10%2B-blue.svg" alt="Python 3.10+"></a>
</p>

<p align="center">
  <img src="assets/social-preview.png" alt="Redwanul Crypto Beginner Toolkit" width="100%">
</p>

<p align="center"><strong>English</strong> &middot; <a href="README.bn.md">বাংলা</a> &middot; <a href="README.zh.md">中文</a> &middot; <a href="https://banglablocks.github.io/redwanul-crypto-toolkit/">Web demo</a> &middot; <a href="docs/faq.md">FAQ</a> &middot; <a href="docs/examples.md">Examples</a></p>

Many beginners lose money not because crypto is hard, but because the language is confusing and scams look professional. This toolkit teaches the words, flags the scams, and explains new ideas like TapeOut's Proof of Design mining — with **no hype, no profit promises, and no financial advice**.

## Features

- 📖 **Glossary (EN / বাংলা / 中文)** — 44 terms explained in one line each; the [web demo](https://banglablocks.github.io/redwanul-crypto-toolkit/) has a prominent **EN | বাংলা | 中文** language switcher (one language at a time, auto-detected from your browser, choice remembered) — basics, safety, and TapeOut vocabulary (NAND, LATCH, Circuit NFT, Proof of Design)
- 🛡️ **Scam checker** — Paste any offer's text; 9 red-flag rules with a 0–100 risk score and plain-language explanations
- 🔗 **Scam-link checker** — Paste any link; checks the address itself (offline, never visits it) for lookalike brand domains, hidden destinations and lure words, explained in your chosen language
- 🎓 **Quiz** — Reproducible beginner quiz generated from the glossary — share a seed, same quiz for friends
- 🔌 **Circuit basics** — NAND truth table + LATCH memory, the two blocks TapeOut designs are built from
- 🧮 **Coin converter** — 12 coins with real logos, live prices (CoinGecko + DexScreener for $BEM) and an exchange/wallet fee comparison; the CLI converter does validated offline arithmetic
- ⚡ **TapeOut / $BEM hub** — Live $BEM price, the 5-step TapeOut flow, emission schedule and halving calculator, 15 ecosystem projects with their X links, and the people behind TapeOut
- 🏆 **TapeOut Campaigns** — 18 live, ongoing and past ecosystem campaigns with rewards, deadlines, countdowns and official source links
- 📜 **TapeOut History** — The full story from Behemoth to today, with videos playing inline (creator credit + source links)
- 🎮 **Games** — Quiz, Ryan BEM Run, Ryan vs Blonskr fighting, Circuit Rush and BEM Miner, all built into the site
- 🤖 **TapeAI agent** — A floating assistant that answers TapeOut, $BEM, campaign and scam-safety questions in EN / বাংলা / 中文

![Animated demo: glossary, scam checker, TapeOut explainer](assets/demo.gif)

![Terminal demo](assets/demo.png)

![How the toolkit fits together](assets/architecture.png)

## Quick start

No dependencies. Python 3.10 or newer is all you need.

```bash
git clone https://github.com/BanglaBlocks/redwanul-crypto-toolkit.git
cd redwanul-crypto-toolkit
python -m redwanul_toolkit --help
```

Or install it as a command:

```bash
pip install .
redwanul-toolkit tapeout
```

## Usage

### Convert a coin amount to USDT value

```bash
$ python -m redwanul_toolkit convert 0.0063 466
0.0063 coin at 466 USDT = 2.94 USDT
```

Bad input is rejected with a clear error instead of a crash or a wrong number:

```bash
$ python -m redwanul_toolkit convert abc 50
Error: amount must be a number, got 'abc'
```

### Look up a term (English + 中文; বাংলা on the website)

```bash
$ python -m redwanul_toolkit glossary nand
NAND [tapeout]
  EN: A basic logic gate and one of TapeOut's two on-chain transistor building blocks.
  BN: মৌলিক logic gate; TapeOut-এর দুই ধরনের on-chain transistor-এর একটি।
  ZH: 一种基本逻辑门，也是 TapeOut 两种链上晶体管积木之一。
```

Browse a whole category with `python -m redwanul_toolkit glossary --category safety`
(categories: `basics`, `safety`, `tapeout`).

### Check an offer for scam red flags

```bash
$ python -m redwanul_toolkit scam-check "Send 10 USDT, get 100 back in 1 hour!"
WARNING: 2 red flag(s) found:
  - Send-to-receive scheme: Sending crypto to 'receive more back' is a classic theft pattern.
  - Urgency pressure: Scammers rush you so you cannot stop and verify.
Do not send money or connect your wallet until you verify independently.
```

It then prints a manual checklist to run before trusting any offer.
A clean result means "no known red flags found" — never "this is safe".

### Check a link before you trust it

```bash
$ python -m redwanul_toolkit link-check "http://binance-login-verify.xyz/claim"
WARNING: 4 warning sign(s) in this link:
  - Not HTTPS
    EN: The address uses http, not https, so the connection is not encrypted. Real exchanges and wallets use https.
    BN: Address-এ https নেই, http আছে — connection নিরাপদ নয়। আসল exchange/wallet সবসময় https ব্যবহার করে।
    ZH: 该地址使用 http 而非 https，连接未加密。真正的交易所和钱包都使用 https。
  - Suspicious domain ending
    ...
  - Lookalike brand domain
    EN: This domain imitates 'binance' but is not the real binance.com. Check every letter yourself.
    ...
  - Lure words in the address
    ...
Risk score: 95/100 (high risk) - a teaching score, not a safety guarantee.
```

The checker never visits the link — it only reads the address. The real
`https://www.binance.com/en` scores 0/100. A low score is never a safety
guarantee; type official addresses yourself.

### Understand TapeOut and $BEM

```bash
$ python -m redwanul_toolkit tapeout --years 9
TapeOut in 5 steps (Proof of Design mining on BNB Chain):
  1. Get NAND + LATCH transistors
  2. Design a circuit on the canvas
  3. Simulate and test the design
  4. Tape out: transistors burn, a Circuit NFT is minted
  5. The Circuit NFT mines $BEM under Proof of Design

$BEM: 21,000,000 max supply, ~7,200/day at first, halving roughly every 4 years.
Daily emission after 9 year(s): ~1,800 $BEM/day
...
```

Full beginner guide: [docs/tapeout-guide.md](docs/tapeout-guide.md).

## Documentation

- [TapeOut & $BEM beginner guide](docs/tapeout-guide.md) — Proof of Design explained simply ([বাংলা](docs/tapeout-guide.bn.md) · [中文](docs/tapeout-guide.zh.md))
- [Web demo: glossary, scam + link checkers, live converter, TapeOut hub, campaigns, history with videos, games and TapeAI](docs/index.html)
- Printable safety poster: [PNG](assets/safety-poster.png) · [PDF](assets/safety-poster.pdf)
- [Glossary](docs/glossary.md) · [বাংলা শব্দকোষ](docs/bangla-glossary.md) · [中文术语表](docs/glossary.zh.md)
- [Scam safety checklist](docs/scam-checklist.md)

## Project structure

```
redwanul_toolkit/
  converter.py   # validated coin -> USDT arithmetic (Decimal, no floats)
  glossary.py    # 44 EN/ZH terms (বাংলা on the website) with search + categories
  quiz.py        # reproducible quiz generated from the glossary
  circuit.py     # NAND truth table + SR latch basics
  scam.py        # red-flag rules engine + manual checklist
  linkcheck.py   # offline scam-link checker (lookalike domains, tricks)
  tapeout.py     # TapeOut flow, $BEM emission schedule, halving math
  cli.py         # argparse CLI: convert / glossary / scam-check /
                  # link-check / tapeout / quiz / circuit
tests/
  test_toolkit.py
docs/
  tapeout-guide.md (+ .bn.md, .zh.md), glossary.md, bangla-glossary.md, glossary.zh.md,
  scam-checklist.md, faq.md, examples.md, index.html (web demo + simulator)
assets/
  social-preview.png, demo.gif, demo.png, architecture.png,
  safety-poster.png / .pdf
```

## Tests

```bash
python -m unittest discover -s tests -v
```

27 unit tests plus doctests cover the converter, glossary, scam and
link checkers,
emission math, and every CLI command. CI runs them on Python 3.10–3.12.

## Roadmap

- [x] Beginner quiz mode (`redwanul-toolkit quiz`)
- [x] Circuit-design basics: NAND truth table + LATCH memory (`redwanul-toolkit circuit`)
- [x] Printable one-page safety poster: [PNG](assets/safety-poster.png) · [PDF](assets/safety-poster.pdf)
- [x] Animated demo GIF + interactive NAND/LATCH simulator in the web demo
- [x] Simplified Chinese README, TapeOut guide, and glossary ([README.zh.md](README.zh.md))
- [x] Scam-link checker (`redwanul-toolkit link-check`) + interactive tabbed web demo
- [ ] Translations contributed by the community

## Contributing

Beginners are especially welcome — if a word confused you, that is exactly
the contribution this project needs. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Disclaimer

Education only. Nothing here is financial advice, a price prediction, or a
recommendation to buy anything. Crypto is risky; verify everything at
official sources and never share your seed phrase.

## License

[MIT](LICENSE) — free to use, copy, and improve.
