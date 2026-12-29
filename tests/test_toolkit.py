"""Tests for the Redwanul toolkit. Run: python -m unittest discover -s tests -v"""

import pathlib
import unittest
from decimal import Decimal

from redwanul_toolkit.cli import main
from redwanul_toolkit.converter import convert, format_usdt
from redwanul_toolkit.glossary import TERMS, categories, search
from redwanul_toolkit.scam import check_offer
from redwanul_toolkit.tapeout import daily_emission_after_years, emission_schedule

DOCS = pathlib.Path(__file__).resolve().parent.parent / "docs"


class ConverterTests(unittest.TestCase):
    def test_basic_conversion(self):
        self.assertEqual(convert("0.0063", "466"), Decimal("2.9358"))
        self.assertEqual(convert(2, 50), Decimal("100"))
        self.assertEqual(convert(0, 999), Decimal("0"))

    def test_format(self):
        self.assertEqual(format_usdt(Decimal("2.9358")), "2.94 USDT")
        self.assertEqual(format_usdt(Decimal("1234567.8")), "1,234,567.80 USDT")

    def test_rejects_bad_input(self):
        for bad in ("abc", "-1", "NaN", "Infinity", ""):
            with self.assertRaises(ValueError):
                convert(bad, 1)
            with self.assertRaises(ValueError):
                convert(1, bad)


class GlossaryTests(unittest.TestCase):
    def test_every_term_is_complete(self):
        for term in TERMS:
            self.assertTrue(term.name and term.english and term.chinese)
            self.assertIn(term.category, categories())

    def test_no_duplicate_names(self):
        names = [term.name.lower() for term in TERMS]
        self.assertEqual(len(names), len(set(names)))

    def test_search(self):
        self.assertEqual([t.name for t in search("nand")], ["NAND"])
        self.assertEqual(search("zzzz-not-a-term"), [])
        tapeout = search("", category="tapeout")
        self.assertTrue(all(t.category == "tapeout" for t in tapeout))
        self.assertGreaterEqual(len(tapeout), 6)


class ScamTests(unittest.TestCase):
    def test_flags_classic_scam(self):
        flags = {f.name for f in check_offer("Send 10 USDT, get 100 back in 1 hour!")}
        self.assertIn("Send-to-receive scheme", flags)
        self.assertIn("Urgency pressure", flags)

    def test_flags_seed_phrase_request(self):
        flags = {f.name for f in check_offer("Enter your seed phrase to verify")}
        self.assertIn("Seed phrase / private key request", flags)

    def test_clean_text_has_no_flags(self):
        self.assertEqual(check_offer("Read the docs and learn how it works."), [])


class TapeOutTests(unittest.TestCase):
    def test_halving_schedule(self):
        schedule = emission_schedule(3)
        self.assertEqual([e.daily_emission for e in schedule],
                         [Decimal("7200"), Decimal("3600"), Decimal("1800")])
        self.assertEqual([e.start_year for e in schedule], [0, 4, 8])

    def test_daily_emission_after_years(self):
        self.assertEqual(daily_emission_after_years(0), Decimal("7200"))
        self.assertEqual(daily_emission_after_years("3.9"), Decimal("7200"))
        self.assertEqual(daily_emission_after_years(4), Decimal("3600"))
        self.assertEqual(daily_emission_after_years(12), Decimal("900"))

    def test_rejects_negative_years(self):
        with self.assertRaises(ValueError):
            daily_emission_after_years(-1)
        with self.assertRaises(ValueError):
            emission_schedule(0)


class CliTests(unittest.TestCase):
    def test_commands_succeed(self):
        self.assertEqual(main(["convert", "2", "50"]), 0)
        self.assertEqual(main(["glossary", "seed"]), 0)
        self.assertEqual(main(["glossary", "--category", "tapeout"]), 0)
        self.assertEqual(main(["scam-check", "guaranteed profit, act now"]), 0)
        self.assertEqual(main(["tapeout", "--years", "9"]), 0)

    def test_bad_convert_returns_error_code(self):
        self.assertEqual(main(["convert", "abc", "50"]), 2)
        self.assertEqual(main(["glossary", "zzzz-not-a-term"]), 1)


if __name__ == "__main__":
    unittest.main()


class V2Tests(unittest.TestCase):
    def test_converter_reverse_and_fee(self):
        from redwanul_toolkit.converter import apply_fee, convert_reverse
        self.assertEqual(convert_reverse("100", "50"), Decimal("2"))
        self.assertEqual(apply_fee(Decimal("100"), "1"), Decimal("99.00"))
        with self.assertRaises(ValueError):
            convert_reverse("100", "0")
        with self.assertRaises(ValueError):
            apply_fee(Decimal("100"), "101")

    def test_glossary_grew_and_categories_balanced(self):
        self.assertGreaterEqual(len(TERMS), 40)
        for cat in ("basics", "safety", "tapeout"):
            self.assertGreaterEqual(len(search("", category=cat)), 8)

    def test_scam_score_and_new_rules(self):
        from redwanul_toolkit.scam import risk_level, risk_score
        self.assertEqual(risk_score("Read the docs, verify officially."), 0)
        self.assertGreaterEqual(
            risk_score("Send 10 USDT, get 100 back in 1 hour!"), 50)
        self.assertEqual(risk_level(80), "high risk")
        flags = {f.name for f in check_offer(
            "Admin will DM you, pay the unlock fee to claim free tokens")}
        self.assertIn("Fake support / admin DM", flags)
        self.assertIn("Unlock fee / tax to withdraw", flags)

    def test_quiz_deterministic_and_gradeable(self):
        from redwanul_toolkit.quiz import grade, make_quiz
        a, b = make_quiz(5, seed=42), make_quiz(5, seed=42)
        self.assertEqual([q.term_name for q in a], [q.term_name for q in b])
        self.assertEqual(grade(a, [q.answer_index for q in a]), (5, 5))
        with self.assertRaises(ValueError):
            make_quiz(9999)

    def test_circuit_basics(self):
        from redwanul_toolkit.circuit import nand, nand_truth_table, sr_latch
        self.assertEqual(nand_truth_table(),
                         [(0, 0, 1), (0, 1, 1), (1, 0, 1), (1, 1, 0)])
        self.assertEqual((nand(1, 1), sr_latch(0, 0, 1)), (0, 1))
        with self.assertRaises(ValueError):
            sr_latch(1, 1, 0)
        with self.assertRaises(ValueError):
            nand(2, 0)

    def test_cli_new_commands(self):
        self.assertEqual(main(["convert", "100", "50", "--reverse"]), 0)
        self.assertEqual(main(["convert", "2", "50", "--fee", "1"]), 0)
        self.assertEqual(main(["quiz", "--count", "3", "--seed", "7"]), 0)
        self.assertEqual(main(["quiz", "--count", "3", "--answers"]), 0)
        self.assertEqual(main(["circuit"]), 0)

    def test_web_demo_simulator_and_chinese_guide(self):
        root = pathlib.Path(__file__).resolve().parent.parent
        html = (root / "docs" / "index.html").read_text(encoding="utf-8")
        for marker in ("toggleNand", "function latch", "NAND(A,B)", "Q = 0"):
            self.assertIn(marker, html)
        # v2.0.0: prominent EN | বাংলা | 中文 switcher, one language at a time
        for marker in ('class="langswitch"', 'data-lang="en"', 'data-lang="bn"',
                       'data-lang="zh"', 'function applyLang', "localStorage",
                       "navigator.language"):
            self.assertIn(marker, html)
        # v2.5.3: campaigns eyebrow removed, polished cards
        self.assertNotIn("03 / CAMPAIGNS", html)
        self.assertIn("camphead", html)
        # v2.5.2: tool names clean Sora, no mid-word breaks
        self.assertNotIn("Syne", html)
        self.assertIn("word-break:normal;overflow-wrap:normal", html)
        # v2.5.1: Campaign button uses navy-on-cream official logo
        camp = html.split('class="btn campaign"',1)[1].split('</a>',1)[0]
        self.assertIn('fill="#f4f3ef"', camp)
        self.assertIn('fill="#192b53"', camp)
        tape = html.split('class="btn tapeout"',1)[1].split('</a>',1)[0]
        self.assertIn('fill="#ffffff"', tape)
        self.assertIn('fill="#111111"', tape)
        # v2.6.0: four playable TapeOut games in the Games hub
        for marker in ('id="panel-run"', 'id="panel-fight"',
                       'id="panel-circuitrush"', 'id="panel-miner"',
                       "Ryan BEM Run", "Ryan vs Blonskr", "Circuit Rush",
                       "BEM Miner", "drawRyan", "drawBlonskr", "MARS",
                       "Back to Games", "runStart", "fightStart",
                       "crStart", "minerTap", "stopAllGames"):
            self.assertIn(marker, html)
        self.assertNotIn("gamecard soon", html)
        # v2.9.0 professional tool interiors + all history videos local
        for marker in ('class="toolhead"', 'class="tlogo"', 'id="linkReasons"',
                       'id="linkHistory"', 'id="coinRow"', 'id="azBar"',
                       'id="flagGrid"', 'id="scamGauge"', 'data-best="run"',
                       'id="pbTable"', "renderToolPro", "pickCoin"):
            self.assertIn(marker, html)
        self.assertNotIn("Watch on X", html)
        # v3.0.0 live converter: 12 coins, live APIs, exchange fees
        for marker in ('id="exList"', 'id="liveStat"', 'id="convCompare"',
                       "fetchLivePrices", "api.coingecko.com",
                       "api.dexscreener.com", "pickExchange",
                       "PancakeSwap", "MetaMask Swap", "Trust Wallet",
                       "coinLogo", "refreshPrice"):
            self.assertIn(marker, html)
        # v3.0.1 price is read-only live-only, no manual mode
        self.assertIn('id="convPrice" type="number" min="0" step="any" value="5" readonly', html)
        self.assertNotIn("priceEdited", html)
        self.assertNotIn("priceManual", html)
        self.assertNotIn("MANUAL", html)
        # v3.1.0 real coin logo files
        for marker in ("assets/coins/", 'class="cimg"', 'class="cname"'):
            self.assertIn(marker, html)
        for coin in ("btc","eth","bnb","sol","xrp","doge","ada","trx",
                     "link","usdt","usdc","bem"):
            self.assertTrue((DOCS / "assets" / "coins" / (coin + ".svg")).exists(), coin)
        # v3.2.0 TapeOut main hub
        self.assertNotIn("02 / TAPEOUT", html)
        for marker in ('id="hubRoot"', "renderHub", "renderHubPrice",
                       "hubAvatar", "Ecosystem projects",
                       "People of TapeOut", "https://x.com/",
                       "TapeOutWorld", "TapeOutCF", "TapeAIAgent",
                       "Fabx_global", "TAPELIQUID", "fruitfly_world",
                       "bitcoin2themars", "FelixWu88888", "Kevin_ZX0",
                       "hubPrice", "HUB_FAQ"):
            self.assertIn(marker, html)
        # v3.2.1 real X profile pictures in people cards + games
        for marker in ("assets/people/", "PIC_RYAN", "PIC_BLON",
                       "drawHeadPic", "object-fit:cover"):
            self.assertIn(marker, html)
        for handle in ("Blonskr","bitcoin2themars","BruceBlue",
                       "FelixWu88888","Kevin_ZX0","RedwanulWeb3"):
            self.assertTrue((DOCS / "assets" / "people" / (handle + ".jpg")).exists(), handle)
        # v3.2.2 real project X pictures + emoji audit
        self.assertIn("assets/projects/", html)
        for handle in ("TapeOutWorld","TapeOutCF","Blonskr","TapeAIAgent",
                       "TapeLaunch","Fabx_global","TAPELIQUID","fruitfly_world",
                       "SIMANLABS","EmberWorldX","alephtape","XLayerOfficial"):
            self.assertTrue((DOCS / "assets" / "projects" / (handle + ".jpg")).exists(), handle)
        for emo in ("👆","🏃","🥊","🎬","⏳","🏆","🧰"):
            self.assertNotIn(emo, html)
        # v3.2.3 game-lag fix + QA pass
        for marker in ("perfTick", "GQ=0.5", "gctx(", "visibilitychange",
                       "_suspended", "liveFailAt", "rw-fight-best",
                       "rw-cr-best", "rw-quiz-best", "m.lifetime"):
            self.assertIn(marker, html)
        for emo in ("📖","🛡","🔗","🧮","🚨","🎉","🗓","🤖","👛","🎨","📜","✅","❌","⏰","⏸"):
            self.assertNotIn(emo, html)
        # v3.2.4 deep fight/run lag fix: pre-rendered arena + sprites
        for marker in ("fightBg()", "headSprite", "fightUpdate",
                       "runBg()", "skyStrip()", "buildingSprite",
                       "obstacleSprite", "blastSprite", "barGrad",
                       "FIGHT.parts.length>40"):
            self.assertIn(marker, html)
        self.assertNotIn("sh(c,1", html)
        # v2.7.0 History + v2.8.0 in-page video playback, pro games
        self.assertNotIn("04 / HISTORY", html)
        for marker in ('class="histhero"', 'id="histStats"',
                       'histVideoCard', "Watch how it works",
                       "TapeSwarm", "TAPELIQUID", "TapeFly", "Fab X",
                       "histIcon", "runDuck", "fightAct('special')", "TapeOut Blast",
                       "assets/videos/tapeout-explained-vexora.mp4",
                       "assets/videos/tapeswarm-blonskr.mp4",
                       "assets/videos/tapeout-explained-vexora.jpg",
                       "assets/videos/tapeswarm-blonskr.jpg",
                       "https://x.com/mdabdurrahim98/status/2129215403004223605",
                       "https://x.com/Blonskr/status/2127237934940135785",
                       "https://x.com/AB_geniuss/status/2137420640512876734",
                       "https://x.com/fruitfly_world/status/2131789425570890199",
                       "assets/videos/tapeliquid-howto-ab.mp4",
                       "assets/videos/tapefly-fruitfly.mp4",
                       "Source on X"):
            self.assertIn(marker, html)
        # v2.5.0: Tools redesign, Games hub, draggable smaller TapeAI
        for marker in ('class="toolsboard"', "toolcard featured",
                       'id="panel-games"', "Sora",
                       "rw-tapeai-pos", "pointerdown", "Games"):
            self.assertIn(marker, html)
        # v2.4.0: TapeAI floating agent widget, offline brain
        for marker in ('id="tapeaiFab"', 'id="tapeaiPanel"', "tapeAiAnswer",
                       "TapeAI Agent", "Jan 24, 2027", "405 BEM"):
            self.assertIn(marker, html)
        self.assertTrue(any("\u0980" <= ch <= "\u09ff" for ch in html),
                        "Bangla translations must be present for the switcher")
        guide = (root / "docs" / "tapeout-guide.zh.md").read_text(encoding="utf-8")
        self.assertIn("Proof of Design", guide)
        self.assertIn("21,000,000", guide)
        for asset in ("demo.gif", "safety-poster.pdf"):
            self.assertTrue((root / "assets" / asset).stat().st_size > 10000)



class ChineseLocalizationTests(unittest.TestCase):
    def test_every_term_has_chinese(self):
        for term in TERMS:
            self.assertTrue(term.chinese, term.name)
        nand = search("nand")[0]
        self.assertIn("逻辑门", nand.chinese)
        bem = search("bem")[0]
        self.assertIn("7,200", bem.chinese)

    def test_chinese_docs_exist_and_link(self):
        root = pathlib.Path(__file__).resolve().parent.parent
        readme = (root / "README.zh.md").read_text(encoding="utf-8")
        for marker in ("中文", "21,000,000", "7,200", "docs/tapeout-guide.zh.md", "docs/glossary.zh.md",
                       "assets/demo.gif"):
            self.assertIn(marker, readme)
        guide = (root / "docs" / "tapeout-guide.zh.md").read_text(encoding="utf-8")
        for marker in ("设计证明", "Proof of Design", "21,000,000", "BNB Chain"):
            self.assertIn(marker, guide)
        glossary = (root / "docs" / "glossary.zh.md").read_text(encoding="utf-8")
        for term in TERMS:
            self.assertIn(term.name, glossary)
            self.assertIn(term.chinese, glossary)


class LinkCheckTests(unittest.TestCase):
    def test_official_sites_score_zero(self):
        from redwanul_toolkit.linkcheck import check_link, link_risk_score
        for url in ("https://www.binance.com/en",
                    "https://github.com/BanglaBlocks/redwanul-crypto-toolkit",
                    "https://metamask.io", "binance.com"):
            self.assertEqual(check_link(url), [], url)
            self.assertEqual(link_risk_score(url), 0, url)

    def test_fake_brand_site_is_high_risk(self):
        from redwanul_toolkit.linkcheck import check_link, link_risk_score
        url = "http://binance-login-verify.xyz/claim"
        names = {f.name for f in check_link(url)}
        self.assertIn("Lookalike brand domain", names)
        self.assertIn("Not HTTPS", names)
        self.assertGreaterEqual(link_risk_score(url), 80)

    def test_tricks_are_flagged(self):
        from redwanul_toolkit.linkcheck import check_link
        cases = {
            "https://bit.ly/3abc": "Shortened link (destination hidden)",
            "https://metarnask.io": "Lookalike brand domain",
            "https://binance.com.evil-site.com/login":
                "Brand name hidden in an unrelated site",
            "http://185.220.1.5/wallet": "Raw IP address",
            "https://xn--bnance-9we.com": "Punycode (hidden characters)",
            "https://banglablocks.github.io/redwanul-crypto-toolkit/":
                "Free-hosting page (anyone can publish)",
        }
        for url, expected in cases.items():
            self.assertIn(expected, {f.name for f in check_link(url)}, url)

    def test_every_flag_is_bilingual_and_cli_works(self):
        from redwanul_toolkit.linkcheck import check_link
        for flag in check_link("http://binance-login-verify.xyz/claim"):
            self.assertTrue(flag.explanation and flag.chinese)
        self.assertEqual(
            main(["link-check", "http://binance-login-verify.xyz/claim"]), 0)
        self.assertEqual(main(["link-check", "https://www.binance.com"]), 0)
        self.assertEqual(main(["link-check", "not a link"]), 2)
        root = pathlib.Path(__file__).resolve().parent.parent
        html = (root / "docs" / "index.html").read_text(encoding="utf-8")
        self.assertIn("checkLink", html)
        self.assertIn("link-check", (root / "README.md").read_text(
            encoding="utf-8"))
