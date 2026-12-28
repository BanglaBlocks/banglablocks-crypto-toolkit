# TapeOut ও $BEM — Beginner Guide (বাংলা)

*[Redwanul Crypto Beginner Toolkit](../README.bn.md)-এর অংশ। শুধু শিক্ষার
জন্য — financial advice নয়, দামের prediction নেই।*
English version: [tapeout-guide.md](tapeout-guide.md)

## এক লাইনে

**TapeOut circuit design-কেই mining বানিয়েছে:** তুমি on-chain-এ একটা
digital circuit design করো, আর সেই finished circuit-টাই — গুদাম ভর্তি
machine নয় — reward token **$BEM** আয় করে। একেই বলে
**Proof of Design (PoD)**।

## কেন এটা আছে

Classic Proof of Work mining-এ (যেমন Bitcoin) যে সবচেয়ে বেশি machine আর
বিদ্যুৎ কিনতে পারে, সে-ই জেতে। TapeOut অন্য প্রশ্ন করে: *সবচেয়ে ভালো
design জিতলে কেমন হয়?* Efficient circuit design করার দক্ষতাই তখন asset —
"design is asset"।

## ধাপে ধাপে কিভাবে কাজ করে

1. **Transistor নাও।** TapeOut-এর দুইটা on-chain building block আছে:
   **NAND** (মৌলিক logic gate) আর **LATCH** (এক bit মনে রাখে এমন memory
   element)। সব digital circuit এমন টুকরো দিয়েই বানানো যায়।
2. **Canvas-এ design করো।** NAND আর LATCH সাজিয়ে circuit বানাও, ঠিক যেভাবে
   chip designer logic সাজায়।
3. **Simulate আর test করো।** Commit করার আগে দেখে নাও circuit-টা সত্যিই
   তোমার design অনুযায়ী কাজ করছে কিনা।
4. **Tape out করো।** Chip manufacturing-এ "tape-out" মানে design finalize
   করা। TapeOut-এ tape out করলে transistor গুলো **burn** হয় আর একটা
   **Circuit NFT** mint হয় — তোমার design, on-chain-এ চিরদিনের জন্য।
5. **Proof of Design দিয়ে mine করো।** Circuit NFT-টাই তোমার miner। ভালো,
   efficient design অপচয়ী design-এর চেয়ে বেশি $BEM আয় করে।

TapeOut চলে **BNB Chain**-এ।

## $BEM token-এর মূল তথ্য

| তথ্য | মান |
|---|---|
| Max supply | 21,000,000 $BEM (hard cap) |
| শুরুর emission | প্রতিদিন ~7,200 $BEM |
| Halving | প্রায় প্রতি ৪ বছরে emission অর্ধেক হয় |
| কিভাবে আয় হয় | Circuit NFT দিয়ে Proof of Design mining |

নিজেই হিসাব করে দেখো:

```bash
python -m redwanul_toolkit tapeout            # flow + পুরো emission schedule
python -m redwanul_toolkit tapeout --years 9  # ৯ বছর পর প্রতিদিনের emission
```

## Beginner safety

- **কেউ লাভের guarantee দিতে পারে না।** কেউ guaranteed $BEM return-এর
  প্রতিশ্রুতি দিলে সেটা scam pattern — offer যাচাই করো:
  `python -m redwanul_toolkit scam-check "..."`
- **Official link নিজে যাচাই করো।** ঠিকানা নিজে type করো; fake site আসল
  design copy করে।
- **Seed phrase কাউকে দিও না।** কোনো TapeOut tool বা moderator কখনো চাইবে না।
- **আগে শেখো।** Proof of Design-এ design-এর quality-ই সব, তাই NAND/LATCH
  logic আগে বোঝাটা free আর ঝুঁকিহীন। Web demo-তে interactive circuit
  simulator-ও আছে: [index.html](index.html)

## Glossary

নতুন শব্দ আটকালে [বাংলা glossary](bangla-glossary.md) দেখো, অথবা চালাও
`python -m redwanul_toolkit glossary --category tapeout`।
