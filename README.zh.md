<h1 align="center">Redwanul 加密新手工具包</h1>

<p align="center"><strong>用简单的话讲清加密 &mdash; 英文、孟加拉文、简体中文。</strong></p>

<p align="center">作者：<a href="https://x.com/RedwanulWeb3"><strong>Redwanul (@RedwanulWeb3)</strong></a> &mdash; 从孟加拉国到区块链。免费、开源。</p>

<p align="center">
  <a href="https://github.com/BanglaBlocks/redwanul-crypto-toolkit/actions/workflows/tests.yml"><img src="https://github.com/BanglaBlocks/redwanul-crypto-toolkit/actions/workflows/tests.yml/badge.svg" alt="tests"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-yellow.svg" alt="License: MIT"></a>
  <a href="pyproject.toml"><img src="https://img.shields.io/badge/python-3.10%2B-blue.svg" alt="Python 3.10+"></a>
</p>

<p align="center">
  <img src="assets/social-preview.png" alt="Redwanul Crypto Beginner Toolkit" width="100%">
</p>

<p align="center"><a href="README.md">English</a> &middot; <a href="README.bn.md">বাংলা</a> &middot; <strong>中文</strong> &middot; <a href="https://banglablocks.github.io/redwanul-crypto-toolkit/">网页演示</a> &middot; <a href="docs/faq.md">FAQ</a> &middot; <a href="docs/examples.md">示例</a></p>

许多新手亏钱，并不是因为加密本身太难，而是因为语言晦涩难懂、骗局又做得像模像样。这个工具包教你看懂术语、识别骗局，并讲清 TapeOut 的「设计证明」（Proof of Design）挖矿等新概念——**没有炒作，没有收益承诺，也不是投资建议**。

## 功能

- 📖 **术语表（EN + বাংলা + 中文）** — 44 个术语，每个一句话讲清——基础、安全，以及 TapeOut 词汇（NAND、LATCH、Circuit NFT、Proof of Design）
- 🛡️ **骗局检测器** — 粘贴任何「机会/邀约」的文字；9 条危险信号规则，给出 0–100 风险分数和通俗易懂的解释
- 🔗 **诈骗链接检测器** — 粘贴任何链接；只检查地址本身（离线，绝不访问该链接），识别仿冒品牌域名、隐藏目的地和诱饵词，并用中文解释
- 🎓 **小测验** — 由术语表生成的可复现新手测验——分享同一个种子，朋友拿到的是同一套题
- 🔌 **电路基础** — NAND 真值表 + LATCH 存储原理，正是 TapeOut 设计所用的两种积木
- 🧮 **代币换算器** — 离线计算代币 → USDT 价值，严格校验输入（不编造「实时价格」）
- ⚡ **TapeOut / $BEM 讲解** — TapeOut 五个步骤，加上 $BEM 发行计划和减半计算器

![Animated demo: glossary, scam checker, TapeOut explainer](assets/demo.gif)

![Terminal demo](assets/demo.png)

![How the toolkit fits together](assets/architecture.png)

## 快速开始

无第三方依赖，只需要 Python 3.10 或更高版本。

```bash
git clone https://github.com/BanglaBlocks/redwanul-crypto-toolkit.git
cd redwanul-crypto-toolkit
python -m redwanul_toolkit --help
```

也可以安装为命令：

```bash
pip install .
redwanul-toolkit tapeout
```

## 使用方法

### 把代币数量换算成 USDT 价值

```bash
$ python -m redwanul_toolkit convert 0.0063 466
0.0063 coin at 466 USDT = 2.94 USDT
```

输入错误时，会给出清楚的报错，而不是崩溃或算出错误数字：

```bash
$ python -m redwanul_toolkit convert abc 50
Error: amount must be a number, got 'abc'
```

### 查询术语（英文 + 孟加拉文 + 中文）

```bash
$ python -m redwanul_toolkit glossary nand
NAND [tapeout]
  EN: A basic logic gate and one of TapeOut's two on-chain transistor building blocks.
  BN: মৌলিক logic gate; TapeOut-এর দুই ধরনের on-chain transistor-এর একটি।
  ZH: 一种基本逻辑门，也是 TapeOut 两种链上晶体管积木之一。
```

用 `python -m redwanul_toolkit glossary --category safety` 可以浏览整个分类
（分类：`basics` 基础、`safety` 安全、`tapeout`）。

### 检测一段邀约文字有没有诈骗信号

```bash
$ python -m redwanul_toolkit scam-check "Send 10 USDT, get 100 back in 1 hour!"
WARNING: 2 red flag(s) found:
  - Send-to-receive scheme: Sending crypto to 'receive more back' is a classic theft pattern.
  - Urgency pressure: Scammers rush you so you cannot stop and verify.
Do not send money or connect your wallet until you verify independently.
```

之后还会打印一份手动核查清单，在相信任何邀约之前逐项检查。
检测结果「干净」只表示「未发现已知危险信号」，绝不等于「这很安全」。

### 打开链接前先检查

```bash
$ python -m redwanul_toolkit link-check "http://binance-login-verify.xyz/claim"
WARNING: 4 warning sign(s) in this link:
  - Not HTTPS
    ZH: 该地址使用 http 而非 https，连接未加密。真正的交易所和钱包都使用 https。
  - Lookalike brand domain
    ZH: 该域名在模仿「binance」，但并不是真正的 binance.com。请逐个字母核对。
  ...
Risk score: 95/100 (high risk) - a teaching score, not a safety guarantee.
```

检测器绝不访问该链接，只读取地址本身。真正的
`https://www.binance.com/en` 得分 0/100。低分绝不等于安全保证；
请自己手动输入官方地址。

### 理解 TapeOut 与 $BEM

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

完整新手指南（中文）：[docs/tapeout-guide.zh.md](docs/tapeout-guide.zh.md)。

## 文档

- [TapeOut 与 $BEM 新手指南（中文）](docs/tapeout-guide.zh.md)——用简单的话讲清设计证明（[English](docs/tapeout-guide.md) · [বাংলা](docs/tapeout-guide.bn.md)）
- [网页演示：术语表、骗局检测、链接检测、NAND/LATCH 模拟器](docs/index.html)
- 可打印安全海报：[PNG](assets/safety-poster.png) · [PDF](assets/safety-poster.pdf)
- [中文术语表](docs/glossary.zh.md) · [English Glossary](docs/glossary.md) · [বাংলা Glossary](docs/bangla-glossary.md)
- [防诈骗安全清单](docs/scam-checklist.md)

## 项目结构

```
redwanul_toolkit/
  converter.py   # validated coin -> USDT arithmetic (Decimal, no floats)
  glossary.py    # 44 EN/BN/ZH terms with search + categories
  quiz.py        # reproducible quiz generated from the glossary
  circuit.py     # NAND truth table + SR latch basics
  scam.py        # red-flag rules engine + manual checklist
  linkcheck.py   # offline scam-link checker（仿冒域名与各种 tricks）
  tapeout.py     # TapeOut flow, $BEM emission schedule, halving math
  cli.py         # argparse CLI: convert / glossary / scam-check /
                  # link-check / tapeout / quiz / circuit
tests/
  test_toolkit.py
docs/
  tapeout-guide.md (+ .bn.md, .zh.md), glossary.md, bangla-glossary.md,
  glossary.zh.md, scam-checklist.md, faq.md, examples.md,
  index.html (web demo + simulator)
assets/
  social-preview.png, demo.gif, demo.png, architecture.png,
  safety-poster.png / .pdf
```

## 测试

```bash
python -m unittest discover -s tests -v
```

27 个单元测试加 doctest，覆盖换算器、术语表、骗局与链接检测器、发行量计算和每一个 CLI 命令。CI 会在 Python 3.10–3.12 上运行它们。

## 路线图

- [x] 新手测验模式（`redwanul-toolkit quiz`）
- [x] 电路设计基础：NAND 真值表 + LATCH 存储（`redwanul-toolkit circuit`）
- [x] 可打印的一页安全海报（EN + বাংলা）：[PNG](assets/safety-poster.png) · [PDF](assets/safety-poster.pdf)
- [x] 动画演示 GIF + 网页演示中的可交互 NAND/LATCH 模拟器
- [x] 完整的孟加拉文 TapeOut 指南（[docs/tapeout-guide.bn.md](docs/tapeout-guide.bn.md)）
- [x] 简体中文 README、TapeOut 指南和术语表（本页、[docs/tapeout-guide.zh.md](docs/tapeout-guide.zh.md)、[docs/glossary.zh.md](docs/glossary.zh.md)）
- [x] 诈骗链接检测器（`redwanul-toolkit link-check`）+ 可交互的标签页网页演示
- [ ] 社区贡献的更多翻译

## 参与贡献

特别欢迎新手——如果你被某个词难住过，那正是这个项目需要的贡献。见 [CONTRIBUTING.md](CONTRIBUTING.md)。

## 免责声明

仅供教育。本项目中的任何内容都不是投资建议、价格预测，也不是购买任何东西的推荐。加密资产风险很高；请通过官方渠道核实一切信息，永远不要分享你的助记词。

## 许可证

[MIT](LICENSE)——可自由使用、复制和改进。
