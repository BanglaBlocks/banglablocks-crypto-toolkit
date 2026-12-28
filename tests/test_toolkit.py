"""Tests for the Redwanul toolkit. Run: python -m unittest discover -s tests -v"""

import pathlib
import unittest
from decimal import Decimal

from redwanul_toolkit.cli import main
from redwanul_toolkit.converter import convert, format_usdt
from redwanul_toolkit.glossary import TERMS, categories, search
from redwanul_toolkit.scam import check_offer
from redwanul_toolkit.tapeout import daily_emission_after_years, emission_schedule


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
            self.assertTrue(term.name and term.english and term.bangla)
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

    def test_web_demo_simulator_and_bangla_guide(self):
        root = pathlib.Path(__file__).resolve().parent.parent
        html = (root / "docs" / "index.html").read_text(encoding="utf-8")
        for marker in ("toggleNand", "function latch", "NAND(A,B)", "Q = 0"):
            self.assertIn(marker, html)
        guide = (root / "docs" / "tapeout-guide.bn.md").read_text(encoding="utf-8")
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
        for marker in ("中文", "21,000,000", "7,200", "README.bn.md",
                       "docs/tapeout-guide.zh.md", "docs/glossary.zh.md",
                       "assets/demo.gif"):
            self.assertIn(marker, readme)
        guide = (root / "docs" / "tapeout-guide.zh.md").read_text(encoding="utf-8")
        for marker in ("设计证明", "Proof of Design", "21,000,000", "BNB Chain"):
            self.assertIn(marker, guide)
        glossary = (root / "docs" / "glossary.zh.md").read_text(encoding="utf-8")
        for term in TERMS:
            self.assertIn(term.name, glossary)
            self.assertIn(term.chinese, glossary)
