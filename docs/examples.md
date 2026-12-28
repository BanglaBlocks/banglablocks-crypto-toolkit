# Examples & recipes

```bash
# Learn one word, in English and Chinese
python -m redwanul_toolkit glossary latch

# Browse every safety term before trusting an offer
python -m redwanul_toolkit glossary --category safety

# Check a suspicious offer (note the risk score)
python -m redwanul_toolkit scam-check "Admin will DM you - claim free tokens, act now!"

# Check a suspicious link before opening it (offline, never visits it)
python -m redwanul_toolkit link-check "http://binance-login-verify.xyz/claim"
python -m redwanul_toolkit link-check "https://www.binance.com/en"

# What is my coin worth, after a 0.1% fee?
python -m redwanul_toolkit convert 0.0063 466 --fee 0.1

# How many coins does 100 USDT buy at 466?
python -m redwanul_toolkit convert 100 466 --reverse

# TapeOut emission after 9 years (two halvings)
python -m redwanul_toolkit tapeout --years 9

# Same quiz for the whole class: share the seed
python -m redwanul_toolkit quiz --count 10 --seed 7
python -m redwanul_toolkit quiz --count 10 --seed 7 --answers

# Circuit basics before your first TapeOut design
python -m redwanul_toolkit circuit
```
