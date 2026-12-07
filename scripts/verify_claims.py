#!/usr/bin/env python3
"""Zero-dependency deterministic verifier for the evidence-chain skill.

Validates:
  1. Every [FACT: ...] line has an ISO date (YYYY-MM-DD) and an explicit primary source.
  2. Every [HYPOTHESIS ...] line declares confidence (low|med|high) and a falsification test (falsify_by:).
  3. High-confidence hypotheses require an explicit evidence/observation count >= 3.
  4. Optional closed_doors.md entries record a date and failure reason.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import sys
from typing import Any

FACT_RE = re.compile(r"\[FACT:\s*(\d{4}-\d{2}-\d{2})\s*\|\s*source:\s*([^\]]+)\]")
HYP_RE = re.compile(
    r"\[HYPOTHESIS\s*\|\s*confidence:\s*(low|med|high)\s*(?:\|\s*obs:\s*(\d+)\s*)?\|\s*falsify_by:\s*([^\]]+)\]"
)
CLOSED_RE = re.compile(r"^\s*-\s*(\d{4}-\d{2}-\d{2})\s*\|[^|]+\|.+")


def verify_ledger(text: str) -> dict[str, Any]:
    errors: list[str] = []
    warnings: list[str] = []
    fact_count = 0
    hyp_count = 0

    for lineno, raw in enumerate(text.splitlines(), start=1):
        line = raw.strip()
        if not line or line.startswith("#") or line.startswith(">"):
            continue
        if "[FACT" in line:
            m = FACT_RE.search(line)
            if not m:
                errors.append(f"Line {lineno}: [FACT] missing ISO date or primary source (`[FACT: YYYY-MM-DD | source: ...]`).")
            else:
                src = m.group(2).strip()
                if len(src) < 4:
                    errors.append(f"Line {lineno}: [FACT] source is too vague (`{src}`).")
                fact_count += 1
        elif "[HYPOTHESIS" in line:
            m = HYP_RE.search(line)
            if not m:
                errors.append(
                    f"Line {lineno}: [HYPOTHESIS] missing confidence or falsify_by (`[HYPOTHESIS | confidence: low|med|high | obs: N | falsify_by: ...]`)."
                )
            else:
                conf = m.group(1)
                obs = int(m.group(2)) if m.group(2) else 0
                if conf == "high" and obs < 3:
                    errors.append(f"Line {lineno}: high-confidence [HYPOTHESIS] requires `obs: >= 3` (found {obs}).")
                if conf == "med" and obs < 2:
                    warnings.append(f"Line {lineno}: med-confidence [HYPOTHESIS] has fewer than 2 observations (obs={obs}).")
                hyp_count += 1

    return {
        "ok": len(errors) == 0,
        "facts": fact_count,
        "hypotheses": hyp_count,
        "errors": errors,
        "warnings": warnings,
    }


def verify_closed_doors(text: str) -> dict[str, Any]:
    entries = 0
    warnings: list[str] = []
    for lineno, raw in enumerate(text.splitlines(), start=1):
        s = raw.strip()
        if s.startswith("- "):
            if CLOSED_RE.match(s):
                entries += 1
            else:
                warnings.append(f"Line {lineno}: closed-door entry should follow `- YYYY-MM-DD | <rejected path> | <evidence/reason>`.")
    return {"ok": True, "entries": entries, "warnings": warnings}


def main() -> int:
    ap = argparse.ArgumentParser(description="Verify evidence-chain claim ledger and closed-doors memory.")
    ap.add_argument("--ledger", type=Path, required=True, help="Path to claim_ledger.md")
    ap.add_argument("--closed-doors", type=Path, default=None, help="Optional path to closed_doors.md")
    args = ap.parse_args()

    if not args.ledger.exists():
        print(json.dumps({"ok": False, "error": f"Ledger not found: {args.ledger}"}, ensure_ascii=False))
        return 1

    ledger_res = verify_ledger(args.ledger.read_text(encoding="utf-8"))
    out: dict[str, Any] = {"ledger": ledger_res}
    ok = ledger_res["ok"]

    if args.closed_doors is not None:
        if not args.closed_doors.exists():
            out["closed_doors"] = {"ok": False, "error": f"File not found: {args.closed_doors}"}
            ok = False
        else:
            cd_res = verify_closed_doors(args.closed_doors.read_text(encoding="utf-8"))
            out["closed_doors"] = cd_res
            ok = ok and cd_res["ok"]

    out["ok"] = ok
    print(json.dumps(out, ensure_ascii=False, indent=2))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
