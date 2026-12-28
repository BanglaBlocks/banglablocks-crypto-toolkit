# TapeOut & $BEM — A Beginner Guide

*Part of the [Redwanul Crypto Beginner Toolkit](../README.md). Education
only — not financial advice, no price predictions.*

## The one-sentence version

**TapeOut turns circuit design into mining:** you design a digital circuit
on-chain, and the finished circuit — not a warehouse of machines — earns
the reward token **$BEM**. This is called **Proof of Design (PoD)**.

## Why it exists

In classic Proof of Work mining (like Bitcoin), whoever buys the most
machines and electricity wins. TapeOut asks a different question: *what if
the best design wins instead?* Your skill at designing an efficient circuit
becomes the asset — "design is asset."

## How it works, step by step

1. **Get transistors.** TapeOut has two on-chain building blocks:
   **NAND** (a basic logic gate) and **LATCH** (a memory element that holds
   one bit). Every digital circuit can be built from pieces like these.
2. **Design on the canvas.** You arrange NAND and LATCH transistors into a
   circuit, the same way a chip designer lays out logic.
3. **Simulate and test.** Check that your circuit actually does what you
   designed it to do, before you commit to it.
4. **Tape out.** In chip manufacturing, "tape-out" means finalizing a design
   for production. On TapeOut, taping out **burns** your transistors and
   mints a **Circuit NFT** — your design, recorded on-chain forever.
5. **Mine with Proof of Design.** The Circuit NFT acts as your miner. A
   better, more efficient design earns more $BEM than a wasteful one.

TapeOut runs on **BNB Chain**.

## $BEM token basics

| Fact | Value |
|---|---|
| Max supply | 21,000,000 $BEM (hard cap) |
| Initial emission | ~7,200 $BEM per day |
| Halving | Emission halves roughly every 4 years |
| Earned by | Proof of Design mining with a Circuit NFT |

Run the numbers yourself:

```bash
python -m redwanul_toolkit tapeout            # flow + full emission schedule
python -m redwanul_toolkit tapeout --years 9  # daily emission after 9 years
```

## Beginner safety notes

- **No one can guarantee profit.** Anyone promising guaranteed $BEM returns
  is running a scam pattern — check offers with
  `python -m redwanul_toolkit scam-check "..."`.
- **Verify official links yourself.** Type official addresses manually;
  fake sites copy real designs.
- **Never share your seed phrase.** No TapeOut tool or moderator will ever
  ask for it.
- **Start by learning.** Design quality is the whole game in Proof of
  Design, so understanding NAND/LATCH logic first is free and riskless.

## Glossary

New words here? See the [glossary](glossary.md) or run
`python -m redwanul_toolkit glossary --category tapeout`.
