# INDEPENDENT RERUN PACKET — CLadder v1 (10,560)

Goal: one external party reproduces the E280 CLadder result **without** the private
engine. This is the single step that would turn the result from "self-reported" into
"reproduced".

## What the reviewer needs
- CLadder v1 (NeurIPS 2023) dataset, official split, SHA-256 of the archive.
- The E280 preregistration, frozen commit and revealed salts:
  `BENCHMARKS/E280/E280_PREREGISTRATION.json`, `E280_PREREGISTRATION_FREEZE.json`,
  `E280_SALTS_REVEALED.json`.
- The reported row: **9,934 / 10,560 (94.07%)**, per-rung 98.24 / 95.53 / 89.43.

## What the reviewer must check
1. The harness never reads `answer`, `groundtruth`, `estimand` or `reasoning`.
2. The engine version matches the frozen hash.
3. The 10,560 per-task rows reproduce the aggregate, per rung and per query type.
4. A swap of the salts changes nothing (the salts are for the capability tracks, not
   the symbolic CLadder track).
5. The result is reported even if it is lower.

## What E280 cannot give the reviewer
**The per-task rows were not stored.** The aggregate is sealed, but a reviewer cannot
recompute 9,934 from the bundle. The rerun packet therefore requires the private
engine to emit rows first, then a reviewer to check them. That is the gap.

## Acceptance
- PASS: rows reproduce 9,934 ± 0 and per-rung within rounding.
- FAIL: any material deviation. A FAIL is published with the same signature as a PASS.
