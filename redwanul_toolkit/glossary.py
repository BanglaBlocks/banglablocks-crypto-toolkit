"""Beginner crypto glossary in English, Bangla, and Simplified Chinese.

Each term has a one-line plain-English definition, a Bangla explanation,
and a Simplified Chinese explanation,
so a beginner in Bangladesh can learn the word and actually understand it.
TapeOut terms are included because circuit-design mining uses vocabulary
(NAND, LATCH, tape-out, Proof of Design) that most glossaries never explain.
"""

from __future__ import annotations

from dataclasses import dataclass, replace

__all__ = ["Term", "TERMS", "search", "categories"]


@dataclass(frozen=True)
class Term:
    """One glossary entry."""

    name: str
    english: str
    bangla: str
    category: str  # "basics", "safety", or "tapeout"
    chinese: str = ""  # filled from _CHINESE below, kept in one place


TERMS: tuple[Term, ...] = (
    # --- Basics ---------------------------------------------------------
    Term("Blockchain", "A public record book shared and verified by many computers.",
         "অনেক কম্পিউটারে ছড়িয়ে থাকা একটি পাবলিক খাতা, যেখানে সব লেনদেন লেখা থাকে।", "basics"),
    Term("Wallet", "An app or device that holds the keys controlling your crypto.",
         "যে অ্যাপ বা ডিভাইসে তোমার crypto-র চাবি থাকে।", "basics"),
    Term("Seed phrase", "12-24 secret words that control a wallet. Whoever has them owns the wallet.",
         "১২-২৪টি গোপন শব্দ। এগুলো যার কাছে, wallet তার। কাউকে কখনো দিও না।", "safety"),
    Term("Private key", "A secret code that proves ownership and signs transactions. Never share it.",
         "মালিকানা প্রমাণের গোপন কোড। কাউকে কখনো শেয়ার করো না।", "safety"),
    Term("Exchange", "A platform where people buy and sell crypto.",
         "যেখানে crypto কেনাবেচা হয়।", "basics"),
    Term("USDT", "A stablecoin designed to stay close to 1 US dollar.",
         "ডলারের দামের সাথে বাঁধা stablecoin, প্রায় ১ ডলার।", "basics"),
    Term("Stablecoin", "A token designed to track a stable asset, usually the US dollar.",
         "স্থির সম্পদের (সাধারণত ডলারের) দামের সাথে বাঁধা token।", "basics"),
    Term("Gas fee", "The network fee paid to process a transaction on a blockchain.",
         "Blockchain-এ লেনদেন করার জন্য network-কে দেওয়া ফি।", "basics"),
    Term("Smart contract", "A program stored on a blockchain that runs automatically when conditions are met.",
         "Blockchain-এ রাখা প্রোগ্রাম, শর্ত পূরণ হলে নিজে নিজে চলে।", "basics"),
    Term("Self-custody", "Holding your own keys instead of leaving coins on an exchange.",
         "Exchange-এ না রেখে নিজের চাবি নিজের কাছে রাখা।", "safety"),
    Term("NFT", "A unique on-chain token; each one is different and cannot be swapped 1-for-1.",
         "অনন্য on-chain token; প্রতিটা আলাদা, একটার বদলে আরেকটা হয় না।", "basics"),
    Term("Airdrop", "Free tokens distributed by a project. Many claimed airdrops are scams.",
         "Project থেকে free token বিতরণ। তবে অনেক airdrop-এর নামে প্রতারণা হয়।", "safety"),
    Term("DYOR", "Do Your Own Research: verify claims yourself before trusting them.",
         "নিজে যাচাই করে তারপর সিদ্ধান্ত নাও।", "safety"),
    Term("Scam", "A trick designed to steal money or wallet access.",
         "লোভ দেখিয়ে টাকা বা wallet নেওয়ার ফাঁদ।", "safety"),
    Term("Halving", "A scheduled cut of new-token emission, usually by half.",
         "নির্ধারিত সময়ে নতুন token তৈরির পরিমাণ অর্ধেক করে দেওয়া।", "basics"),
    Term("Max supply", "The maximum number of tokens that will ever exist.",
         "সর্বোচ্চ যতগুলো token কখনো তৈরি হবে।", "basics"),
    # --- TapeOut --------------------------------------------------------
    Term("TapeOut", "A protocol where you design circuits on-chain; the finished circuit becomes a miner.",
         "On-chain circuit design করার protocol; তৈরি circuit-টাই miner হয়ে যায়।", "tapeout"),
    Term("NAND", "A basic logic gate and one of TapeOut's two on-chain transistor building blocks.",
         "মৌলিক logic gate; TapeOut-এর দুই ধরনের on-chain transistor-এর একটি।", "tapeout"),
    Term("LATCH", "A memory element that holds a bit; TapeOut's second on-chain transistor building block.",
         "এক bit ধরে রাখে এমন memory element; TapeOut-এর দ্বিতীয় transistor।", "tapeout"),
    Term("Tape out (verb)", "To finalize a circuit design. On TapeOut, the transistors are burned and a Circuit NFT is minted.",
         "Circuit design চূড়ান্ত করা। TapeOut-এ transistor burn হয়ে Circuit NFT তৈরি হয়।", "tapeout"),
    Term("Circuit NFT", "The on-chain NFT minted when you tape out; it acts as your miner.",
         "Tape out করলে যে NFT তৈরি হয়; সেটাই তোমার miner হিসেবে কাজ করে।", "tapeout"),
    Term("Proof of Design (PoD)", "TapeOut mining where better circuit design, not more machines, earns more $BEM.",
         "TapeOut-এর mining পদ্ধতি: বেশি মেশিন নয়, ভালো design-ই বেশি $BEM আনে।", "tapeout"),
    Term("$BEM", "TapeOut's reward token: 21M max supply, about 7,200 emitted per day at first, halving roughly every 4 years.",
         "TapeOut-এর reward token: সর্বোচ্চ ২১ মিলিয়ন, শুরুতে দিনে প্রায় ৭,২০০, প্রায় ৪ বছরে halving।", "tapeout"),
    # --- More basics & safety ------------------------------------------
    Term("Address", "A public string that identifies a wallet or contract on-chain.",
         "Wallet বা contract চেনার public ঠিকানা।", "basics"),
    Term("Transaction", "A signed action recorded on a blockchain, such as sending coins.",
         "Blockchain-এ লেখা একটি signed কাজ, যেমন coin পাঠানো।", "basics"),
    Term("Block", "A batch of transactions added to the chain together.",
         "একসাথে chain-এ যোগ হওয়া অনেক transaction-এর গুচ্ছ।", "basics"),
    Term("Coin vs Token", "A coin runs on its own blockchain; a token runs on another chain.",
         "Coin-এর নিজের blockchain থাকে; token অন্য chain-এ চলে।", "basics"),
    Term("DApp", "An app whose core logic runs in smart contracts instead of one server.",
         "যে app-এর মূল logic smart contract-এ চলে।", "basics"),
    Term("Liquidity", "How easily an asset can be bought or sold without moving its price much.",
         "দাম বেশি না নাড়িয়ে কত সহজে কেনাবেচা করা যায়।", "basics"),
    Term("Volatility", "How sharply a price moves up and down. Crypto is usually very volatile.",
         "দাম কতটা ওঠানামা করে। Crypto-তে এটা সাধারণত অনেক বেশি।", "basics"),
    Term("Market cap", "Price multiplied by circulating supply; a rough size measure.",
         "দাম গুণ circulating supply; আকার বোঝার মোটামুটি হিসাব।", "basics"),
    Term("Circulating supply", "Tokens currently available in the market, not locked or unissued.",
         "বাজারে এখন যত token আছে, lock করা বা তৈরি না হওয়া বাদে।", "basics"),
    Term("Mining", "Earning new tokens by doing verifiable work for a network.",
         "Network-এর জন্য যাচাইযোগ্য কাজ করে নতুন token আয় করা।", "basics"),
    Term("Proof of Work (PoW)", "Mining where more computing power (hashrate) earns more.",
         "যে mining-এ বেশি computing power মানেই বেশি আয়।", "basics"),
    Term("Staking", "Locking tokens to help secure a network in exchange for rewards.",
         "Reward-এর জন্য token lock করে network সুরক্ষায় সাহায্য করা।", "basics"),
    Term("Bridge", "A tool that moves assets between blockchains. Bridges are a common hack target.",
         "এক chain থেকে অন্য chain-এ সম্পদ নেওয়ার মাধ্যম। Hack-এর ঝুঁকি বেশি।", "safety"),
    Term("Phishing", "Fake sites or messages that imitate real ones to steal keys or funds.",
         "আসল সেজে চাবি বা টাকা চুরি করার ভুয়া site/message।", "safety"),
    Term("Rug pull", "When a project team takes the money and abandons the project.",
         "Project-এর লোকজন টাকা নিয়ে পালিয়ে যাওয়া।", "safety"),
    Term("Contract address", "The exact on-chain address of a token contract. Always verify it officially.",
         "Token contract-এর সঠিক on-chain ঠিকানা। সবসময় official source থেকে যাচাই করো।", "safety"),
    # --- More TapeOut ----------------------------------------------------
    Term("Transistor", "A tiny switch; billions of them make a chip. TapeOut puts them on-chain.",
         "ছোট্ট switch; কোটি কোটি মিলে chip হয়। TapeOut এগুলোকে on-chain এনেছে।", "tapeout"),
    Term("Logic gate", "A circuit that takes bits in and produces a bit out, like NAND.",
         "Bit নিয়ে bit বের করে এমন circuit, যেমন NAND।", "tapeout"),
    Term("Truth table", "A table showing a gate's output for every possible input.",
         "সব সম্ভাব্য input-এর জন্য output দেখানো table।", "tapeout"),
    Term("Canvas", "TapeOut's design surface where you arrange NAND and LATCH blocks.",
         "TapeOut-এ যেখানে NAND আর LATCH সাজিয়ে design করা হয়।", "tapeout"),
    Term("BNB Chain", "The blockchain network TapeOut runs on.",
         "যে blockchain network-এ TapeOut চলে।", "tapeout"),
)


# Simplified Chinese definitions, keyed by term name. Kept together so a
# translator can review all of them in one place.
_CHINESE: dict[str, str] = {
    "Blockchain": "区块链：由许多计算机共同保存和验证的公开账本。",
    "Wallet": "钱包：保存控制你加密资产的密钥的应用或设备。",
    "Seed phrase": "助记词：12–24 个秘密单词，掌握它的人就掌握钱包，绝不能告诉任何人。",
    "Private key": "私钥：证明所有权并签署交易的秘密代码，绝不能分享。",
    "Exchange": "交易所：人们买卖加密资产的平台。",
    "USDT": "一种旨在与 1 美元保持接近的稳定币。",
    "Stablecoin": "稳定币：旨在锚定稳定资产（通常是美元）的代币。",
    "Gas fee": "燃气费：在区块链上处理交易时支付给网络的费用。",
    "Smart contract": "智能合约：存储在区块链上的程序，条件满足时自动运行。",
    "Self-custody": "自我托管：自己保管密钥，而不是把币留在交易所。",
    "NFT": "一种独一无二的链上代币，每一个都不同，不能一对一互换。",
    "Airdrop": "空投：项目免费发放代币；许多所谓空投其实是诈骗。",
    "DYOR": "自己做研究：在相信任何说法之前，先亲自核实。",
    "Scam": "诈骗：用来骗取钱财或钱包权限的骗局。",
    "Halving": "减半：按计划削减新代币的发行量，通常减为一半。",
    "Max supply": "最大供应量：一种代币最多能存在的总量。",
    "TapeOut": "一个在链上设计电路的协议；设计完成的电路本身会成为矿机。",
    "NAND": "一种基本逻辑门，也是 TapeOut 两种链上晶体管积木之一。",
    "LATCH": "锁存器：能保存一个比特的存储元件，也是 TapeOut 的第二种链上晶体管积木。",
    "Tape out (verb)": "流片（定版）：完成电路设计。在 TapeOut 上，晶体管会被销毁，并铸造一个 Circuit NFT。",
    "Circuit NFT": "电路 NFT：流片时铸造的链上 NFT，它就是你的矿机。",
    "Proof of Design (PoD)": "设计证明（PoD）：TapeOut 的挖矿方式——电路设计越好，而不是机器越多，获得的 $BEM 越多。",
    "$BEM": "TapeOut 的奖励代币：最大供应量 2100 万，初期每天约发行 7,200 枚，约每 4 年减半一次。",
    "Address": "地址：标识链上钱包或合约的公开字符串。",
    "Transaction": "交易：记录在区块链上的已签名操作，例如转账。",
    "Block": "区块：一批一起被加入链上的交易。",
    "Coin vs Token": "原生币与代币：原生币运行在自己的区块链上；代币运行在另一条链上。",
    "DApp": "去中心化应用：核心逻辑运行在智能合约中，而不是单一服务器上的应用。",
    "Liquidity": "流动性：一种资产能多容易地买卖而不大幅影响其价格。",
    "Volatility": "波动性：价格上下波动的剧烈程度；加密资产通常波动很大。",
    "Market cap": "市值：价格乘以流通供应量，是衡量规模的粗略指标。",
    "Circulating supply": "流通供应量：目前在市场上可流通的代币，不包括锁定或尚未发行的部分。",
    "Mining": "挖矿：通过为网络完成可验证的工作来获得新代币。",
    "Proof of Work (PoW)": "工作量证明（PoW）：算力（哈希率）越多，收益越多的挖矿方式。",
    "Staking": "质押：锁定代币以帮助维护网络安全，并换取奖励。",
    "Bridge": "跨链桥：在不同区块链之间转移资产的工具，也是常见的黑客攻击目标。",
    "Phishing": "钓鱼：仿冒真实网站或消息，窃取密钥或资金的骗局。",
    "Rug pull": "跑路：项目方拿走资金并放弃项目。",
    "Contract address": "合约地址：代币合约在链上的确切地址，务必通过官方渠道核实。",
    "Transistor": "晶体管：微小的开关，数十亿个晶体管组成一颗芯片；TapeOut 把它们搬到了链上。",
    "Logic gate": "逻辑门：输入比特、输出比特的电路，例如 NAND。",
    "Truth table": "真值表：列出逻辑门在所有可能输入下输出的表格。",
    "Canvas": "画布：TapeOut 的设计界面，你在这里排列 NAND 和 LATCH 模块。",
    "BNB Chain": "TapeOut 运行所在的区块链网络。",
}

TERMS = tuple(replace(term, chinese=_CHINESE[term.name]) for term in TERMS)

def categories() -> tuple[str, ...]:
    """Return the sorted category names present in the glossary."""
    return tuple(sorted({term.category for term in TERMS}))


def search(query: str, *, category: str | None = None) -> list[Term]:
    """Return terms matching *query* (case-insensitive substring of the name).

    An empty query returns every term. ``category`` optionally restricts the
    result to one of :func:`categories`.

    >>> [t.name for t in search("nand")]
    ['NAND']
    """
    needle = query.strip().lower()
    results = [
        term for term in TERMS
        if (not needle or needle in term.name.lower())
        and (category is None or term.category == category)
    ]
    return sorted(results, key=lambda term: term.name.lower())
