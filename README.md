# evidence-chain

[![Tests](https://img.shields.io/badge/tests-3%2F3%20passing-111111?style=flat-square)](#run-tests)
[![Dependencies](https://img.shields.io/badge/dependencies-zero%20(Python%203)-111111?style=flat-square)](#quick-start)
[![License: MIT](https://img.shields.io/badge/license-MIT-111111?style=flat-square)](LICENSE)
[![Agents](https://img.shields.io/badge/agents-Claude%20Code%20%7C%20Codex%20%7C%20Antigravity-111111?style=flat-square)](#supported-agents)

**Primary-source verification, default-skeptic falsification, and closed-doors failure memory for AI coding & research agents.**

![evidence-chain 10-second verification demo](./assets/evidence_chain_demo_minimal.gif)

## Why
AI agents routinely repeat unverified secondary summaries, over-state confidence after a single trial, and retry approaches that already failed in previous sessions. `evidence-chain` enforces three deterministic guardrails with zero external dependencies:

1. **Primary-Source `[FACT]` Gate** — No claim enters `[FACT]` without an ISO date and a primary source (paper, official doc, commit, or reproducible local command).
2. **Falsification-First `[HYPOTHESIS]` Gate** — Every hypothesis must declare a concrete `falsify_by` test and observation count (`high` confidence requires `obs >= 3`).
3. **Closed Doors Memory** — Disproved paths and dead-end tools are logged in `closed_doors.md` so future sessions skip known traps.

## Architecture

```text
  Agent Proposal / Finding
             |
             v
  +---------------------------+     Fail      +-------------------------+
  | 1. Primary-Source Gate    | ------------> | Rejected / Needs Source |
  |    ([FACT] + ISO + URL)   |               +-------------------------+
  +---------------------------+
             | Pass
             v
  +---------------------------+   Disproved   +-------------------------+
  | 2. Skeptic Falsification  | ------------> | 3. closed_doors.md      |
  |    (falsify_by + obs>=3)  |               |    (Skip in Future Runs)|
  +---------------------------+               +-------------------------+
             | Pass
             v
  +---------------------------+
  | Deterministic CLI Check   | --> verify_claims.py (JSON exit 0 / 1)
  +---------------------------+
```

## Supported Agents

| Agent / IDE | Integration Path | Works Out of the Box |
| :--- | :--- | :---: |
| **Claude Code** | Copy `SKILL.md` into `.claude/skills/evidence-chain/` | Yes |
| **Codex CLI** | Copy `SKILL.md` into `.agents/skills/evidence-chain/` | Yes |
| **Antigravity** | Copy `SKILL.md` into `.agents/skills/evidence-chain/` | Yes |
| **CI / Pre-commit** | Run `python3 scripts/verify_claims.py` directly | Yes |

## 30-Second Quick Demo

```bash
python3 scripts/verify_claims.py \
  --ledger templates/claim_ledger.md \
  --closed-doors templates/closed_doors.md
```

Sample output (verified live):

```json
{
  "ledger": {
    "ok": true,
    "facts": 1,
    "hypotheses": 1,
    "errors": [],
    "warnings": []
  },
  "closed_doors": {
    "ok": true,
    "entries": 1,
    "warnings": []
  },
  "ok": true
}
```

## Quick Start
1. Copy `SKILL.md`, `scripts/`, and `templates/` into your repository or agent skill directory.
2. Record verified findings in `claim_ledger.md` and failed attempts in `closed_doors.md`.
3. Run `verify_claims.py` before committing or finalizing a research/coding report (returns non-zero exit code on ungrounded `[FACT]` or inflated `[HYPOTHESIS]` confidence).

## Run Tests
```bash
python3 tests/test_verify_claims.py
# Expected: ALL TESTS PASSED (3/3)
```

## License
MIT License — Copyright (c) 2026 LaplaceZETA.
