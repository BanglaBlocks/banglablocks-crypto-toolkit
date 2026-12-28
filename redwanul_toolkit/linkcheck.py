"""Scam-link checker: spot the warning signs in a URL, offline.

This is a teaching tool, not a guarantee. It never visits the link; it
only reads the address itself for known trick patterns: lookalike brand
domains (``binance-login-verify.xyz``), punycode/homoglyph hosts, raw IP
addresses, URL shorteners, brand names hidden in a subdomain or path of
an unrelated site, free-hosting pages anyone can publish, and more.

A clean result means "no known warning signs in the address", never
"this site is safe". Always type official addresses yourself.
"""

from __future__ import annotations

import ipaddress
import re
from dataclasses import dataclass
from urllib.parse import urlparse

__all__ = ["LinkFlag", "check_link", "link_risk_score"]

#: Well-known crypto brands and their real domains. A domain that merely
#: *contains* one of these names is not the real site.
OFFICIAL_DOMAINS: dict[str, tuple[str, ...]] = {
    "binance": ("binance.com",),
    "coinbase": ("coinbase.com",),
    "metamask": ("metamask.io",),
    "trustwallet": ("trustwallet.com",),
    "ledger": ("ledger.com",),
    "trezor": ("trezor.io",),
    "pancakeswap": ("pancakeswap.finance",),
    "uniswap": ("uniswap.org",),
    "opensea": ("opensea.io",),
    "phantom": ("phantom.app",),
    "okx": ("okx.com",),
    "bybit": ("bybit.com",),
    "kucoin": ("kucoin.com",),
    "kraken": ("kraken.com",),
    "bnbchain": ("bnbchain.org",),
    "ethereum": ("ethereum.org",),
    "bitcoin": ("bitcoin.org",),
    "solana": ("solana.com",),
    "github": ("github.com",),
    "telegram": ("telegram.org", "t.me"),
    "twitter": ("twitter.com", "x.com"),
}

_SHORTENERS = {
    "bit.ly", "tinyurl.com", "t.co", "goo.gl", "rb.gy", "cutt.ly",
    "is.gd", "s.id", "rebrand.ly", "shorturl.at",
}

#: TLDs that appear very often in throwaway scam sites. Not proof alone.
_SUSPICIOUS_TLDS = {
    "xyz", "top", "click", "buzz", "work", "live", "online", "site",
    "fun", "icu", "rest", "loan", "win", "zip", "mov", "quest", "cfd",
}

#: Anyone can publish a page on these in minutes, including scammers.
_FREE_HOSTING = (
    "github.io", "netlify.app", "vercel.app", "pages.dev", "web.app",
    "firebaseapp.com", "blogspot.com", "wordpress.com", "weebly.com",
    "wixsite.com", "repl.co", "glitch.me", "herokuapp.com", "surge.sh",
)

_LURE_WORDS = (
    "claim", "airdrop", "free", "bonus", "giveaway", "login", "verify",
    "wallet", "connect", "secure", "update", "reward", "gift", "prize",
)

# Digit/letter swaps scammers use: binance -> b1nance, metamask -> metarnask.
_HOMOGLYPH_FIXES = str.maketrans({"0": "o", "1": "l", "3": "e", "5": "s"})


@dataclass(frozen=True)
class LinkFlag:
    """One warning sign found in a link, explained in three languages."""

    name: str
    explanation: str
    bangla: str
    chinese: str
    severity: int = 15  # 0-100 teaching score, not a safety guarantee


def _flag(name: str, en: str, bn: str, zh: str, severity: int) -> LinkFlag:
    return LinkFlag(name=name, explanation=en, bangla=bn, chinese=zh,
                    severity=severity)


def _edit_distance(a: str, b: str) -> int:
    """Levenshtein distance, for spotting typosquat domains."""
    if abs(len(a) - len(b)) > 2:
        return 99
    row = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        prev, row[0] = row[0], i
        for j, cb in enumerate(b, 1):
            cur = min(row[j] + 1, row[j - 1] + 1, prev + (ca != cb))
            prev, row[j] = row[j], cur
    return row[-1]


def _registrable(host: str) -> str:
    """Last two labels of *host* (good enough for teaching checks)."""
    parts = host.split(".")
    return ".".join(parts[-2:]) if len(parts) >= 2 else host


def check_link(url: str) -> list[LinkFlag]:
    """Return the warning signs found in *url* (empty list if none known).

    Raises ValueError if the text does not look like a link at all.

    >>> check_link("https://www.binance.com/en")
    []
    >>> [f.name for f in check_link("http://binance-login-verify.xyz/claim")]
    ['Not HTTPS', 'Suspicious domain ending', 'Lookalike brand domain', 'Lure words in the address']
    """
    text = url.strip()
    if not text or " " in text:
        raise ValueError(f"not a link: {url!r}")
    if "://" not in text:
        text = "https://" + text
    parsed = urlparse(text)
    host = (parsed.hostname or "").lower()
    if not host or "." not in host and host != "localhost":
        raise ValueError(f"not a link: {url!r}")

    flags: list[LinkFlag] = []
    registrable = _registrable(host)
    labels = host.split(".")
    main_label = labels[-2] if len(labels) >= 2 else labels[0]
    # On free-hosting suffixes (name.github.io) the owner's name is the
    # label before the suffix, not the suffix itself.
    for free in _FREE_HOSTING:
        if host.endswith("." + free):
            owner = host[: -(len(free) + 1)].split(".")[-1]
            main_label = owner
            registrable = f"{owner}.{free}"
            break
    path = (parsed.path or "").lower()
    official = {domain for domains in OFFICIAL_DOMAINS.values()
                for domain in domains}
    is_official = registrable in official

    if parsed.scheme == "http":
        flags.append(_flag(
            "Not HTTPS",
            "The address uses http, not https, so the connection is not "
            "encrypted. Real exchanges and wallets use https.",
            "Address-এ https নেই, http আছে — connection নিরাপদ নয়। "
            "আসল exchange/wallet সবসময় https ব্যবহার করে।",
            "该地址使用 http 而非 https，连接未加密。真正的交易所和钱包都使用 https。",
            20))
    elif parsed.scheme not in ("https",):
        flags.append(_flag(
            "Unusual link type",
            f"The link starts with '{parsed.scheme}://' instead of https://. "
            "That is not how normal websites are opened.",
            f"Link শুরু হয়েছে '{parsed.scheme}://' দিয়ে, https:// দিয়ে নয়। "
            "সাধারণ website এভাবে খোলে না।",
            f"该链接以「{parsed.scheme}://」开头，而不是 https://，这不是打开普通网站的方式。",
            40))

    try:
        ipaddress.ip_address(host)
        flags.append(_flag(
            "Raw IP address",
            "The site hides behind a number address instead of a name. "
            "Real services use a readable domain name.",
            "Site-এর নামের বদলে শুধু সংখ্যার address। আসল service-এর "
            "পড়া যায় এমন domain নাম থাকে।",
            "该网站用一串数字地址代替域名。真正的服务都有可读的域名。",
            35))
    except ValueError:
        pass

    if any(label.startswith("xn--") for label in labels):
        flags.append(_flag(
            "Punycode (hidden characters)",
            "The domain contains 'xn--', meaning hidden foreign characters "
            "are disguised to look like a familiar name.",
            "Domain-এ 'xn--' আছে, মানে লুকানো অন্য ভাষার অক্ষর দিয়ে "
            "পরিচিত নামের মতো সাজানো হয়েছে।",
            "域名中含有「xn--」，说明隐藏的外文字母被伪装成熟悉的名称。",
            35))
    elif not host.isascii():
        flags.append(_flag(
            "Lookalike characters in domain",
            "The domain uses non-English letters that can look identical "
            "to English ones (a classic fake-site trick).",
            "Domain-এ ইংরেজি নয় এমন অক্ষর আছে, যেগুলো দেখতে ইংরেজি "
            "অক্ষরের মতোই লাগতে পারে — fake site-এর পুরনো কৌশল।",
            "域名使用了非英文字母，看起来可能与英文字母一模一样——这是假网站的经典手法。",
            40))

    if "@" in text.split("://", 1)[-1].split("/", 1)[0]:
        flags.append(_flag(
            "Hidden real destination (@ trick)",
            "Everything before '@' is decoration; the browser really goes "
            "to the part after it. Scammers hide the true site this way.",
            "'@'-এর আগের অংশটা শুধু সাজানো; browser আসলে যায় '@'-এর "
            "পরের অংশে। Scammer-রা এভাবে আসল site লুকায়।",
            "「@」前面的部分只是装饰，浏览器真正打开的是「@」后面的地址。骗子常用这招隐藏真实网站。",
            35))

    if registrable in _SHORTENERS:
        flags.append(_flag(
            "Shortened link (destination hidden)",
            "A link shortener hides where you will really land. Never "
            "connect a wallet after following a shortened link.",
            "Short link আসল গন্তব্য লুকিয়ে রাখে। এমন link থেকে গিয়ে "
            "কখনো wallet connect করো না।",
            "短链接隐藏了真正的目的地。千万不要通过短链接打开的页面连接钱包。",
            25))

    tld = labels[-1]
    if tld in _SUSPICIOUS_TLDS and not is_official:
        flags.append(_flag(
            "Suspicious domain ending",
            f"'.{tld}' endings are cheap and very common on throwaway "
            "scam sites. Real brands rarely use them.",
            f"'.{tld}' দিয়ে শেষ হওয়া domain সস্তা, আর ভুয়া scam site-এ "
            "খুব বেশি দেখা যায়। আসল brand সাধারণত এগুলো ব্যবহার করে না।",
            f"「.{tld}」结尾的域名很便宜，在一次性诈骗网站上非常常见。真正的品牌很少使用。",
            15))

    if len(labels) >= 5:
        flags.append(_flag(
            "Too many subdomains",
            "The address stacks many names before the real domain. The "
            "real site is only the last part; the rest is decoration.",
            "আসল domain-এর আগে অনেক নাম সাজানো আছে। আসল site শুধু "
            "শেষের অংশটা, বাকিটা সাজানো।",
            "真实域名前面堆了很多名字。真正的网站只是最后那部分，前面都是装饰。",
            20))

    if not is_official:
        cleaned = main_label.replace("-", "").translate(
            _HOMOGLYPH_FIXES).replace("rn", "m")
        for brand, domains in OFFICIAL_DOMAINS.items():
            if brand in main_label.replace("-", "") or cleaned == brand \
                    or _edit_distance(cleaned, brand) == 1 and len(brand) >= 5:
                flags.append(_flag(
                    "Lookalike brand domain",
                    f"This domain imitates '{brand}' but is not the real "
                    f"{' or '.join(domains)}. Check every letter yourself.",
                    f"এই domain '{brand}'-এর মতো সাজানো, কিন্তু আসল "
                    f"{' বা '.join(domains)} নয়। প্রতিটা অক্ষর নিজে মিলিয়ে দেখো।",
                    f"该域名在模仿「{brand}」，但并不是真正的 "
                    f"{' 或 '.join(domains)}。请逐个字母核对。",
                    45))
                break
        else:
            subdomain = ".".join(labels[:-2])
            if any(brand in subdomain or brand in path
                   for brand in OFFICIAL_DOMAINS):
                flags.append(_flag(
                    "Brand name hidden in an unrelated site",
                    "A famous brand name appears in the subdomain or page "
                    "path, but the real domain belongs to someone else.",
                    "বিখ্যাত brand-এর নাম subdomain বা page-এর ঠিকানায় আছে, "
                    "কিন্তু আসল domain অন্য কারো।",
                    "知名品牌的名字出现在子域名或页面路径里，但真实域名属于别人。",
                    40))

    if any(host == free or host.endswith("." + free) for free in _FREE_HOSTING):
        flags.append(_flag(
            "Free-hosting page (anyone can publish)",
            "Anyone can publish a page on this hosting in minutes, "
            "including scammers copying a real site's design.",
            "এই hosting-এ যে কেউ মিনিটে page বানাতে পারে, আসল site-এর "
            "design নকল করা scammer-ও।",
            "任何人都可以在这种免费托管上几分钟发布页面，包括抄袭真网站设计的骗子。",
            20))

    lure_hits = [word for word in _LURE_WORDS
                 if word in host or word in path]
    if lure_hits and not is_official:
        flags.append(_flag(
            "Lure words in the address",
            "Words like "
            + ", ".join(sorted(set(lure_hits))[:3])
            + " in the address itself are bait: real sites do not need "
            "to promise 'claim/free/bonus' in their domain.",
            "Address-এর ভিতরেই 'claim/free/bonus' জাতীয় লোভ দেখানো শব্দ "
            "আছে। আসল site-এর domain-এ এসব লেখার দরকার হয় না।",
            "地址本身含有 claim/free/bonus 这类诱饵词。真正的网站不需要在域名里承诺这些。",
            15))

    digits = sum(ch.isdigit() for ch in main_label)
    if digits >= 3 or main_label.count("-") >= 3:
        flags.append(_flag(
            "Messy domain name",
            "Real brand domains are short and clean. Many digits or "
            "hyphens usually mean a throwaway registration.",
            "আসল brand-এর domain ছোট আর পরিষ্কার হয়। অনেক সংখ্যা বা "
            "hyphen মানে সাধারণত অল্পদিনের ভুয়া registration।",
            "真正的品牌域名简短干净。很多数字或连字符通常意味着临时注册的假域名。",
            15))

    if len(text) > 120 or re.search(r"/[a-z0-9]{24,}", path):
        flags.append(_flag(
            "Very long / random-looking address",
            "Unusually long addresses with random letter strings are "
            "often generated to dodge blocklists.",
            "অস্বাভাবিক লম্বা, এলোমেলো অক্ষরের address সাধারণত blocklist "
            "এড়াতে বানানো হয়।",
            "异常长、带随机字符串的地址，通常是为了躲避黑名单而生成的。",
            10))

    try:
        port = parsed.port
    except ValueError:
        port = None
        flags.append(_flag(
            "Broken port in address",
            "The address contains an invalid port number, which normal "
            "website links do not have.",
            "Address-এ ভুল port number আছে, সাধারণ website link-এ এমন থাকে না।",
            "地址中含有无效的端口号，普通网站链接不会这样。",
            20))
    if port and port not in (80, 443):
        flags.append(_flag(
            "Unusual port number",
            f"The link forces port {port}. Normal websites use the "
            "standard port and do not show one.",
            f"Link-এ জোর করে port {port} দেওয়া আছে। সাধারণ website-এ "
            "port দেখানো থাকে না।",
            f"该链接强制使用 {port} 端口。普通网站使用标准端口，不会显示端口号。",
            20))

    return flags


def link_risk_score(url: str) -> int:
    """Teaching risk score 0-100 for *url* (capped at 100).

    A low score never means "safe" - it only means few known patterns matched.

    >>> link_risk_score("https://www.binance.com/en")
    0
    >>> link_risk_score("http://binance-login-verify.xyz/claim") >= 80
    True
    """
    return min(100, sum(flag.severity for flag in check_link(url)))
