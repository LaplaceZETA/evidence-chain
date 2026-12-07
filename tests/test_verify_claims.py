#!/usr/bin/env python3
"""Unit tests for evidence-chain verify_claims.py."""

from __future__ import annotations

from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import verify_claims as vc  # noqa: E402


def test_valid_ledger() -> None:
    text = (
        "# Ledger\n"
        "- [FACT: 2026-12-06 | source: https://example.com/spec] Verified spec.\n"
        "- [HYPOTHESIS | confidence: high | obs: 3 | falsify_by: Run counter-benchmark] Tested across 3 runs.\n"
    )
    res = vc.verify_ledger(text)
    assert res["ok"] is True, res
    assert res["facts"] == 1 and res["hypotheses"] == 1


def test_rejects_undated_fact_and_unsupported_high_confidence() -> None:
    text = (
        "- [FACT] Someone said it is fast.\n"
        "- [HYPOTHESIS | confidence: high | obs: 1 | falsify_by: test] Premature certainty.\n"
    )
    res = vc.verify_ledger(text)
    assert res["ok"] is False
    assert len(res["errors"]) == 2


def test_closed_doors() -> None:
    text = "- 2026-12-06 | Unverified shortcut | Failed reproducible benchmark.\n"
    res = vc.verify_closed_doors(text)
    assert res["ok"] is True and res["entries"] == 1


class TestVerifyClaims(unittest.TestCase):
    def test_valid_ledger(self) -> None:
        test_valid_ledger()

    def test_rejects_undated_fact_and_unsupported_high_confidence(self) -> None:
        test_rejects_undated_fact_and_unsupported_high_confidence()

    def test_closed_doors(self) -> None:
        test_closed_doors()


if __name__ == "__main__":
    test_valid_ledger()
    test_rejects_undated_fact_and_unsupported_high_confidence()
    test_closed_doors()
    print("ALL TESTS PASSED (3/3)")
