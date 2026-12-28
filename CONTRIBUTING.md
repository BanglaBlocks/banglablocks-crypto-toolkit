# Contributing

Thank you for helping beginners learn crypto safely. You do not need to be
an expert — if a word or idea confused you, explaining it clearly is the
most valuable contribution this project can receive.

## Ways to contribute

- **Add a glossary term** in `redwanul_toolkit/glossary.py` with a one-line
  English definition and a Chinese explanation.
- **Improve a translation.** Natural, simple Chinese beats literal translation.
- **Add a scam pattern** to `redwanul_toolkit/scam.py` with a plain-language
  explanation, plus a test.
- **Fix documentation** or add a beginner guide under `docs/`.
- **Report a bug** with the exact command you ran and what happened.

## Rules

1. **Education only.** No financial advice, price predictions, referral
   links, or token promotion.
2. **Facts must be verifiable.** Link an official source in your pull
   request for any protocol claim.
3. **Tests must pass.** Run before submitting:

   ```bash
   python -m unittest discover -s tests -v
   ```

4. **Keep it simple.** One clear sentence beats a paragraph of jargon —
   our readers are beginners.

## Submitting

Fork the repo, make your change on a branch, and open a pull request
describing what you changed and why. Small, focused pull requests are
reviewed fastest.
