# Eval Card — CLadder v1 (full, 10,560)

- **Claim:** the symbolic Pearl 3-rung engine answers causal queries above an observational baseline.
- **Experiment:** E280, preregistered, salts committed and revealed.
- **Effect:** 9,934/10,560 (94.07%) vs 6,645 (62.93%); +3,510 wins / −221 losses; Holm p 4.0e-300.
- **By rung:** association 98.24%, intervention 95.53%, counterfactual 89.43%.
- **Selection-independent:** yes — official dataset, no selection on answers.
- **Matched comparison:** observational-only baseline on the same rows.
- **Repeat:** one preregistered run. Per-task rows were **not stored**; only aggregates.
- **Falsifier:** a rerun below the baseline, or a harness that reads `answer`/`groundtruth` (the engine is checked not to).
- **Limit:** symbolic engine, not a neural model; 0 model calls on this track.
- **Status:** SUPPORTED.
