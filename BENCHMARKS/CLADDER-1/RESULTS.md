# CLADDER-1 — CLadder v1 full 10,560, per-task rows

External frontier benchmark, **10,560 per-task rows** (the gap E280 left: E280 stored only aggregates).

- Engine: `cain/cain2027/e280/cladder_full_10560.py::run_cladder_v1_full_10560` (frozen E280 engine)
- Dataset: CLadder v1 (Jin et al., NeurIPS 2023), SHA-256 `59ecdc5ac2a6b458…`
- 0 model calls, ~2.1 s
- Verifier: **12/12** from the shipped rows + dataset

## Result

| Arm | Solved | Accuracy |
|---|---|---|
| CAIN symbolic 3-rung | **9,934 / 10,560** | **94.07%** |
| Observational baseline | 6,645 / 10,560 | 62.93% |

By rung: association 3,230/3,288 (98.24%) · intervention 3,141/3,288 (95.53%) · counterfactual 3,563/3,984 (89.43%).

## What this is

A **per-task re-execution** of E280's frozen engine on the same dataset. It is not a new
preregistration. It adds the row-level evidence E280 did not store, so a reviewer can
recompute every number from `ROWS.jsonl`.

## Limit

Symbolic engine, not a neural model. 0 model calls. Same team wrote the engine; no
external attestation. A symbolic solver doing well on CLadder v1 is a capability
statement about causal query types, not general intelligence.

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL.**
