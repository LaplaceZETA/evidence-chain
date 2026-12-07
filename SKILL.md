---
name: evidence-chain
description: >-
  Primary-source verification, default-skeptic falsification check, and closed-doors failure memory
  for AI coding and research agents (Claude Code, Codex CLI, Antigravity). Separates verified [FACT]
  entries with dated primary sources from [HYPOTHESIS] claims, blocks unsupported leaps, and logs
  disproved paths so agents stop repeating failed assumptions.
---

# evidence-chain: Primary-Source & Falsification Verification Skill

Built by **LaplaceZETA** (MIT License). Works identically across Claude Code, Codex CLI, and Antigravity.

## Core Principle
Treat every non-trivial claim, benchmark, architectural bet, or market assertion as **unverified (`KILL` by default)** until it clears three deterministic checks:
1. **Primary-Source Traceability**: Cite the original source (paper, official docs, repository commit, raw measurement, or reproducible command) with an explicit publication/observation date (`YYYY-MM-DD`). Secondary summaries alone cannot promote a claim to `[FACT]`.
2. **Active Falsification Check**: Before recommending a plan or conclusion, generate at least one concrete disconfirming query or counter-evidence test. If counter-evidence invalidates the claim, move it to `closed_doors.md` instead of silently dropping it.
3. **Fact / Hypothesis Separation**: Record observations in `claim_ledger.md` using strict tags:
   - `[FACT: YYYY-MM-DD | source: <url-or-command>]` — Directly observed or primary-source verified.
   - `[HYPOTHESIS | confidence: low/med/high | falsify_by: <test>]` — Inference or working model. Fewer than 3 independent observations caps confidence at `low`.

## Workflow
1. **Gather Primary Evidence**: Read primary sources or run reproducible local commands. Reject undated hearsay or marketing claims without benchmarks.
2. **Run Counter-Evidence Pass (Skeptic)**: Explicitly search for failure modes, caveats, scope limits, or contradicting benchmarks.
3. **Update Ledger & Closed Doors**:
   - Append verified claims and bounded hypotheses to `claim_ledger.md` (see `templates/claim_ledger.md`).
   - Record disproved hypotheses, dead-end tools, and rejected shortcuts in `closed_doors.md` (see `templates/closed_doors.md`) with date and reason so future sessions never repeat them.
4. **Deterministic Lint**: Run the zero-dependency Python verifier before finalizing:
   ```bash
   python3 scripts/verify_claims.py --ledger claim_ledger.md --closed-doors closed_doors.md
   ```
   Fix any reported contract errors (undated facts, missing sources, high confidence without evidence, or missing falsification criteria).
