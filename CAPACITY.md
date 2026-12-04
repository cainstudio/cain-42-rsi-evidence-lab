# CAPACITY — the measured RSI bottleneck

Three sealed studies, same substrate, different capacities. The evidence says memory
capacity is binding, and no retention algorithm substitutes for stored capability.

## RTR-1 — retention and capacity

| Arm | Items | Sealed primary |
|---|---|---|
| FROZEN | 0 | 0.000 |
| REC32 | 32 | 0.095 |
| REC64 | 64 | 0.188 |
| REC128 | 128 | 0.345 |
| GROW | 144 | **0.576** |
| UTILITY64 | 64 | 0.275 |
| RANDOM64 | 64 | 0.207 |
| FIRST64 | 64 | 0.313 |
| UTILITY64_2X | 64 | 0.166 |

Verdict: **capacity is binding**, the capacity curve is supported, principled retention
helps at a fixed budget, search is not the lever, multigeneration compounding holds.

## RTR-2 — the capacity ceiling

| Arm | Items | Sealed primary |
|---|---|---|
| FROZEN | 0 | 0.000 |
| REC64 | 64 | 0.125 |
| REC256 | 256 | 0.517 |
| GROW | 480 | **0.795** |
| UTILITY64 | 64 | 0.195 |
| UTILITY256 | 256 | 0.513 |

Verdict: **CAPACITY_CEILING_SUPPORTED**; 256 beats 64 by +0.39, and an unconstrained
480-item library is not below 256.

## RTR-3 — partitioning and replication

Capacity replicates. Partitioning does **not** beat eviction or utility at the same
capacity (PART64 0.076, PART128 0.204, PARTMIX64 0.185 vs UTILITY64 0.273).

## What this means

- **More stored capability pays, with diminishing returns.** 32 → 64 → 128 → 144 items:
  0.095 → 0.188 → 0.345 → 0.576. 64 → 256 → 480: 0.125 → 0.517 → 0.795.
- **No retention trick substitutes for capacity.** Utility, recency, first, random and
  partitioning all sit below the unconstrained library at the same mining budget.
- **The next honest cycle** is a genuinely larger memory (more items, more generations)
  or a substrate whose tasks need fewer distinct behaviours — not another eviction rule.
- **RTR-4** (a further capacity study) is **preregistered but has no sealed report**; it
  is not claimed.

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED.**
