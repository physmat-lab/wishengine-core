"""Tests for WishEngine Core open primitive contract checker and 8-domain seed engine."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from wishengine_core.checker import check_intent_source, run_all_open_seeds


class WishEngineCoreTests(unittest.TestCase):
    def test_check_open_intent_example_and_reject_unbounded_while(self) -> None:
        ex_path = Path(__file__).resolve().parent.parent / "examples" / "jade_optics.mf"
        ok_res = check_intent_source(ex_path.read_text(encoding="utf-8"))
        self.assertTrue(ok_res["ok"], f"Unexpected errors: {ok_res}")
        self.assertIn("energy_conserving_shade", ok_res["intents"])
        self.assertIn("wish_jade_pipeline", ok_res["pipes"])

        bad_src = "intent bad(in x: [1; N]) contract { tol: 1e-4 } {\n  while x > 0 {\n    x = x - 1\n  }\n}\n"
        bad_res = check_intent_source(bad_src)
        self.assertFalse(bad_res["ok"])
        self.assertTrue(any("max_iter" in e for e in bad_res["errors"]))

    def test_cross_domain_wish_examples_validate_cleanly(self) -> None:
        ex_dir = Path(__file__).resolve().parent.parent / "examples"
        wish_files = sorted(ex_dir.glob("*.wish"))
        self.assertGreaterEqual(len(wish_files), 3)
        for wf in wish_files:
            res = check_intent_source(wf.read_text(encoding="utf-8"))
            self.assertTrue(res["ok"], f"{wf.name} failed: {res}")
            self.assertGreaterEqual(len(res["intents"]), 3)
            self.assertGreaterEqual(len(res["pipes"]), 1)

    def test_run_all_eight_golden_domain_seeds_produce_verifiable_merkle_chain(self) -> None:
        report = run_all_open_seeds()
        self.assertEqual(report["domains_covered"], 8)
        self.assertTrue(report["all_passed"])
        self.assertEqual(len(report["merkle_root"]), 64)
        self.assertGreater(report["avg_bench_score"], 9200)
        prev = "GENESIS"
        for rec in report["receipts"]:
            self.assertEqual(rec["prev_receipt_hash"], prev)
            prev = rec["receipt_hash"]


if __name__ == "__main__":
    unittest.main()
