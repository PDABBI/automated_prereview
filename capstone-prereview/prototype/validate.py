#!/usr/bin/env python3
"""Compare prototype output with hand-derived expectations for each sample.

Usage: python prototype/validate.py   (run from the capstone-prereview folder)
Exit code 0 if every sample matches, 1 otherwise.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "prototype"))

from prereview import run  # noqa: E402  (import follows the sys.path insert above)

FIELDS = ["doc_type", "verdict", "style_score", "completeness_score", "style_counts", "completeness_counts"]


def main():
    failures = 0
    for exp_path in sorted((ROOT / "expected").glob("*.json")):
        exp = json.loads(exp_path.read_text(encoding="utf-8"))
        result = run((ROOT / exp["sample"]).read_text(encoding="utf-8"))
        print(f"\n== {exp['sample']}")
        for field in FIELDS:
            if field not in exp:  # only compare fields the expectation file sets
                continue
            got, want = result[field], exp[field]
            if got == want:
                print(f"  PASS  {field}: {got}")
            else:
                failures += 1
                print(f"  FAIL  {field}: expected {want}, got {got}")
    print(f"\n{failures} mismatch(es).")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
