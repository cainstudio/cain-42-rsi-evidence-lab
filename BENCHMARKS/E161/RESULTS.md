# E161 — Full-Scale Superorganism (external benchmarks)

Merkle root `ae6a4bb3fd8c0969e7b5671637ab01af285411ddf706ac35ea736be6c2284293`.
No OMEGA seal (this study predates the seal registry).

## External benchmarks
- **CLadder v1 full 10,560:** v3 **9,417 (89.18%)**; v0 57.18%.
- **ARC-AGI-1:** **5/120** and **15/400** (local public split, not an official leaderboard run).
- **ARC-AGI-2:** **0/120**.

## The result that matters
**Independent replication FAILED.** `independent_replication.json`: replicated=false,
mean diff **−0.03581**, 95% CI [−0.10585, +0.03422], one-sided p **0.8409** (n=120).
Unseen-code transfer also negative: −0.04208, p 0.8649 (n=160).

Gates: **8 PASS / 4 PARTIAL / 0 FAIL**. Hypotheses: 4/8 supported or replicated.

## Limit
"Independent" here means a separate OS subprocess on the same host and team — not an
external third party. The replication is a negative and is published as one.

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL.**
