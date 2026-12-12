#!/usr/bin/env python3
"""Unit tests for the scoring and verdict logic.

Run from anywhere:
    python prototype/test_prereview.py
    python -m unittest discover -s prototype

Standard library only. These tests guard the core logic (score deductions and
verdict boundaries) so rule weights can be tuned without silently moving a verdict.
"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from prereview import run, score, verdict  # noqa: E402

STYLE_DEDUCTIONS = {"error": 5, "warning": 2, "suggestion": 0.5}


def f(severity):
    return {"severity": severity}


class ScoreTests(unittest.TestCase):
    def test_no_findings_is_100(self):
        self.assertEqual(score([], STYLE_DEDUCTIONS), 100.0)

    def test_each_severity_deducts_its_weight(self):
        self.assertEqual(score([f("error")], STYLE_DEDUCTIONS), 95.0)
        self.assertEqual(score([f("warning")], STYLE_DEDUCTIONS), 98.0)
        self.assertEqual(score([f("suggestion")], STYLE_DEDUCTIONS), 99.5)

    def test_deductions_accumulate(self):
        findings = [f("error"), f("warning"), f("suggestion")]
        self.assertEqual(score(findings, STYLE_DEDUCTIONS), 92.5)

    def test_score_floors_at_zero(self):
        findings = [f("error")] * 30
        self.assertEqual(score(findings, STYLE_DEDUCTIONS), 0.0)

    def test_needs_review_does_not_deduct(self):
        self.assertEqual(score([f("needs review")], STYLE_DEDUCTIONS), 100.0)


class VerdictTests(unittest.TestCase):
    def test_any_error_forces_not_ready_even_at_full_score(self):
        v, combined = verdict(100, 100, [f("error")])
        self.assertEqual(v, "Not ready")
        self.assertEqual(combined, 100.0)

    def test_combined_below_70_is_not_ready(self):
        v, _ = verdict(60, 60, [])
        self.assertEqual(v, "Not ready")

    def test_70_boundary_is_ready_with_fixes(self):
        v, combined = verdict(70, 70, [])
        self.assertEqual(combined, 70.0)
        self.assertEqual(v, "Ready with fixes")

    def test_a_warning_caps_at_ready_with_fixes(self):
        v, _ = verdict(100, 100, [f("warning")])
        self.assertEqual(v, "Ready with fixes")

    def test_89_is_ready_with_fixes(self):
        v, combined = verdict(89, 89, [])
        self.assertEqual(combined, 89.0)
        self.assertEqual(v, "Ready with fixes")

    def test_90_boundary_is_ready_for_review(self):
        v, combined = verdict(90, 90, [])
        self.assertEqual(combined, 90.0)
        self.assertEqual(v, "Ready for review")

    def test_clean_document_is_ready_for_review(self):
        v, combined = verdict(100, 100, [f("suggestion"), f("needs review")])
        self.assertEqual(v, "Ready for review")

    def test_combined_is_the_average(self):
        _, combined = verdict(80, 90, [])
        self.assertEqual(combined, 85.0)


class EndToEndTests(unittest.TestCase):
    def test_minimal_clean_how_to_reaches_ready_for_review(self):
        result = run(Path("samples/sample-draft-04.md").read_text(encoding="utf-8")) \
            if Path("samples/sample-draft-04.md").exists() else None
        if result is None:  # allow running from the prototype/ directory
            result = run((Path(__file__).resolve().parent.parent
                          / "samples" / "sample-draft-04.md").read_text(encoding="utf-8"))
        self.assertEqual(result["verdict"], "Ready for review")
        self.assertEqual(result["doc_type"], "how-to")


if __name__ == "__main__":
    unittest.main(verbosity=2)
