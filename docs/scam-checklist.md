# Scam Safety Checklist

Before trusting any crypto offer, giveaway, or link, check:

- [ ] Is it from the project's official account and official website?
- [ ] Is the website address exactly correct, letter by letter?
- [ ] Are the reward rules written clearly, with dates and conditions?
- [ ] Can you verify the token contract address from an official source?
- [ ] Does it promise guaranteed profit? If yes, walk away.
- [ ] Does it ask for your seed phrase or private key? Never share them.
- [ ] Does it pressure you to act in minutes? Stop and verify first.

## Check an offer automatically

```bash
python -m redwanul_toolkit scam-check "Send 10 USDT, get 100 back in 1 hour!"
```

The checker flags known red-flag phrases and explains each one.
A clean result means no *known* red flags — it is never a guarantee of safety.

## Check a link before opening it

```bash
python -m redwanul_toolkit link-check "http://binance-login-verify.xyz/claim"
```

The link checker reads only the address (it never visits the site) and
flags lookalike brand domains, hidden destinations, shorteners, lure
words and other fake-site tricks, explained in English, Bangla and
Chinese. A low score is never a safety guarantee — type official
addresses yourself.

**Rule:** if something feels too good to be true, stop and verify first.
