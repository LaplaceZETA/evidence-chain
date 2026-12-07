# evidence-chain

**Primary-source verification, default-skeptic falsification, and closed-doors failure memory for AI coding & research agents.**

Works out of the box with **Claude Code**, **Codex CLI**, and **Antigravity** (standard `SKILL.md` + zero-dependency Python 3 verifier).

## Why
AI agents routinely repeat unverified secondary summaries, over-state confidence after a single trial, and retry approaches that already failed in previous sessions. `evidence-chain` enforces three deterministic guardrails:

1. **Primary-Source `[FACT]` Gate** — No claim enters `[FACT]` without an ISO date and a primary source (paper, official doc, commit, or reproducible local command).
2. **Falsification-First `[HYPOTHESIS]` Gate** — Every hypothesis must declare a concrete `falsify_by` test and observation count (`high` confidence requires `obs >= 3`).
3. **Closed Doors Memory** — Disproved paths and dead-end tools are logged in `closed_doors.md` so future sessions skip known traps.

## Quick Start
```bash
# Copy SKILL.md into your agent skills directory, then verify your ledger:
python3 scripts/verify_claims.py \
  --ledger templates/claim_ledger.md \
  --closed-doors templates/closed_doors.md
```

## Run Tests
```bash
python3 tests/test_verify_claims.py
```

## License
MIT License — Copyright (c) 2026 LaplaceZETA.
