# RSI LAB — start here

This is the reading path for a recursive-self-improvement scientist. It is built to be
spent hours in: every claim points at a sealed bundle, a verifier, a control and a limit.

## 10 minutes — verify the strongest external result

```bash
cd BENCHMARKS/E280
python3 -I verify_e280_offline.py .
```

Expected: `ok: true`, 21/21 checks, 47 ARC witnesses re-applied, 167 API calls
reconciled. Then read `RESULTS.md` and notice the **0/120 public evaluation**.

## 1 hour — the shape of the evidence

1. `CLAIMS-EVIDENCE-MATRIX.md` — 18 claims with selection-independence, matched
   compute, repeats and status.
2. `EVAL-CARDS/` — one card per decisive claim: effect, MDE, controls, falsifier.
3. `NEGATIVES.md` — 140 sealed negatives.
4. `DEEP-DIVE-NUGGETS.md` — the buried results, including a **failed replication**.

## 1 day — do the work

1. Pick a study from `CATALOG.md`.
2. Read its `*_PREREGISTRATION*.json`, then its `*_RERUN_REPORT*.json` / `*_RUN_REPORT*.json`.
3. Run its `verify_*_offline.py` from a clean copy.
4. Read its `*_LIMITATIONS*.md` and its negative rows.
5. Try to break it with `RERUN-PROTOCOL.md`.

## Deep dive — the lab's own rules

- `METHODS.md` — the 2026 RSI audit schema, controls and the MDE gate.
- `RERUN-PROTOCOL.md` — what a rerun must satisfy.
- `PER-TASK-ROWS.md` — why a total without rows is not checkable.
- `RETRACTIONS.md` — every correction, kept visible.
- `GLOSSARY.md` — terms, controls and failure modes.

## Tours

- `TOURS/10-minutes.md`
- `TOURS/1-hour.md`
- `TOURS/1-day.md`
- `TOURS/deep-dive.md`

## Honest header

Constructed microcosms plus one external-benchmark line. Same team wrote tasks,
evaluator and verifier. **0 external attestations.** No AGI, no open-ended RSI, no
superorganism capability claim.

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED.**
