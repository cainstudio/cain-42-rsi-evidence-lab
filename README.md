> **New here? Start with `RSI-LAB.md`.** It gives 10-minute, 1-hour, 1-day and deep-dive paths through the record.

# CAIN-42 — RSI Lab

A public lab for **recursive-self-improvement evidence**: what was claimed, what was
tested, what failed, and what a reviewer can re-run. The lab is deliberately boring
about claims and precise about controls.

**Status: AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED.**
Constructed microcosms plus one external-benchmark line. External verification of this repository: open.

## Start here

| File | What it answers |
|---|---|
| `BENCHMARKS/E280/` | The external-benchmark run: CLadder v1 (10,560), ARC-AGI-2 (1,120), HumanEval (164, partial) |
| `CLAIMS-EVIDENCE-MATRIX.md` | Every headline claim mapped to its experiment, controls and status |
| `EVAL-CARDS/` | One card per decisive claim: effect, MDE, controls, falsifier, limits |
| `RERUN-PROTOCOL.md` | The rules a rerun must satisfy before it counts |
| `COMPUTE-LEDGER.csv` | Compute and money spent per run, so "matched budget" is auditable |
| `SYSTEM-CARD.md` | Intended use, out-of-scope use, safety posture |
| `RETRACTIONS.md` | Corrections and superseded results, kept visible |
| `NEGATIVES.md` | 140 sealed negative results |

## What this lab does not do

It does not claim AGI, open-ended RSI, or superorganism capability. The name is
scoped: **E155's general claim is not supported; E356 supports only governed
collective correctness under Byzantine error.** The external ARC-AGI-2 public-eval
result is **0/120** and is published as such.

## Verify

```bash
cd BENCHMARKS/E280
python3 -I verify_e280_offline.py .
```

The auditor imports no CAIN code. It checks the sealed bundle, the Merkle root and
the reported numbers.

## Provenance

This lab mirrors `cainstudio/Cain-42` (full history) and the curated branch
`rsi-evidence-2026-12` (tag `rsi-evidence-2026-12-03`). Every study cited here has a
sealed bundle with a manifest, Merkle root and standalone verifier.

Team: Vincent Noriega (founder) and his two co-founders — never a one-person effort.

## Additions

- `BENCHMARKS/E161/` — the full-scale study whose independent replication **failed**.
- `DEEP-DIVE-NUGGETS.md` — 12 buried results worth surfacing, with paths.
- `SUBMIT.md` — leaderboard packet, **not submitted**.
- `RERUN-PACKET.md` — what an external CLadder rerun needs (and what E280 cannot give).
- `PER-TASK-ROWS.md` — why a benchmark total without rows is not checkable.

## Plain English

- `PLAIN-ENGLISH.md` — what the scoped name actually means, with the analogy and the limits.

## External verification of CAIN-42
[Amanda](https://github.com/cainstudio/cain-42-external-review-ledger) signed a paid offline review of 100 public repositories (165 checks, 8 December 2026). [Darla Brown](https://zenodo.org/records/25246277) signed a reproduction of the frozen KSR-81R engine (15 December 2026; raw output not public yet). Neither covered this repository.
