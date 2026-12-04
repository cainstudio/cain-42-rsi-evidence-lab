# E280 — External Benchmark Results

Sealed bundle: OMEGA-000000252 ALLOWED · verifier 21/21 · tamper 16/16 rejected.

## CLadder v1 — full 10,560 (NeurIPS 2023)
- CAIN symbolic 3-rung: **9,934 / 10,560 (94.07%)**
- Observational baseline: **6,645 (62.93%)**
- +3,510 wins / −221 losses · Holm p = 4.0e-300
- Rung 1 98.24% · Rung 2 95.53% · Rung 3 89.43%

## ARC-AGI-2 — 1,120
- Training split: **47 / 1,000 (4.70%)** exact, every solved witness re-executed offline
- Public evaluation: **0 / 120**
- The 0/120 is the headline. The 47 training solves are per-task witnesses in
  `E280_WITNESSES.json` (program + inputs + expected output).

## HumanEval — 164
- Single-shot Claude Haiku 4.5: **144 / 156 (92.3%)**
- Halted at 156/164 by shared-key credit exhaustion. **PARTIAL**, not 164/164.
- Spend: $0.3246 across 167 calls.

## What is not here

- **Per-task CLadder rows were not stored**; only aggregate counts and contrasts. A
  reviewer can re-run the engine (private) but cannot recompute the 10,560 row-level
  results from this bundle. That is a real limitation, stated rather than hidden.
- The ARC witnesses are per-task and re-executable.
- No external attestation.

## Verify

```bash
python3 -I verify_e280_offline.py .
```

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL.**
