<h1 align="center">Redwanul Crypto Beginner Toolkit</h1>

<p align="center"><strong>Crypto সহজ ভাষায় &mdash; English, বাংলা আর 中文।</strong></p>

<p align="center">তৈরি করেছেন <a href="https://x.com/RedwanulWeb3"><strong>Redwanul (@RedwanulWeb3)</strong></a>। Free এবং open source।</p>

<p align="center">
  <a href="https://github.com/BanglaBlocks/redwanul-crypto-toolkit/actions/workflows/tests.yml"><img src="https://github.com/BanglaBlocks/redwanul-crypto-toolkit/actions/workflows/tests.yml/badge.svg" alt="tests"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-yellow.svg" alt="License: MIT"></a>
  <a href="pyproject.toml"><img src="https://img.shields.io/badge/python-3.10%2B-blue.svg" alt="Python 3.10+"></a>
</p>

<p align="center">
  <img src="assets/social-preview.png" alt="Redwanul Crypto Beginner Toolkit" width="100%">
</p>

<p align="center"><a href="README.md">English</a> &middot; <strong>বাংলা</strong> &middot; <a href="README.zh.md">中文</a> &middot; <a href="https://banglablocks.github.io/redwanul-crypto-toolkit/">Web demo</a></p>

অনেক beginner টাকা হারায় crypto কঠিন বলে নয়, ভাষা বুঝতে না পেরে আর
scam-কে আসল মনে করে। এই toolkit শব্দগুলো শেখায়, scam-এর লক্ষণ ধরিয়ে
দেয়, আর TapeOut-এর Proof of Design mining সহজ করে বোঝায় —
**কোনো hype নেই, লাভের প্রতিশ্রুতি নেই, financial advice নেই।**

## যা যা আছে

- **📖 Glossary** — ৪৪টি term, English + বাংলা + 中文, basics / safety / TapeOut
- **🛡️ Scam checker** — Offer-এর লেখা দিলে red flag আর risk score বলবে
- **🔗 Scam-link checker** — Link দিলে address দেখেই fake site-এর লক্ষণ বলবে (link খুলবে না), বাংলা ব্যাখ্যাসহ
- **🧮 Converter** — Coin ↔ USDT হিসাব, fee সহ, ভুল input-এ সুন্দর error
- **⚡ TapeOut explainer** — ৫ ধাপে Proof of Design + $BEM emission calculator
- **🎓 Quiz** — Glossary থেকেই প্রশ্ন, seed share করে বন্ধুদের সাথে খেলো
- **🔌 Circuit basics** — NAND truth table আর LATCH সহজ ভাষায়

## শুরু করো

```bash
git clone https://github.com/BanglaBlocks/redwanul-crypto-toolkit.git
cd redwanul-crypto-toolkit
python -m redwanul_toolkit glossary nand
python -m redwanul_toolkit link-check "http://binance-login-verify.xyz/claim"
python -m redwanul_toolkit tapeout
```

![Animated demo](assets/demo.gif)

## আরো পড়ো

- [TapeOut ও $BEM beginner guide (বাংলা)](docs/tapeout-guide.bn.md)
- [বাংলা glossary](docs/bangla-glossary.md) · [中文术语表](docs/glossary.zh.md) · [Scam checklist](docs/scam-checklist.md)
- [TapeOut guide (中文)](docs/tapeout-guide.zh.md) · [中文 README](README.zh.md)
- [Web demo: 44-term glossary, scam + link checker, converter, quiz, NAND/LATCH simulator, emission calculator](docs/index.html)
- Printable safety poster: [PNG](assets/safety-poster.png) · [PDF](assets/safety-poster.pdf)
- English README: [README.md](README.md)

## সতর্কতা

শুধু শিক্ষার জন্য। এটা financial advice নয়। Seed phrase কাউকে কখনো দিও না।
License: [MIT](LICENSE)
