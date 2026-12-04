# CLAIMS — EVIDENCE MATRIX

Each row is a claim, the experiment that tests it, and the controls that decide whether the test counts.
`Sel` = evaluation on tasks unused for selection. `Compute` = matched-budget or explicit control.
`Repeat` = independent reruns/seeds. `Status` uses the 2026 RSI audit vocabulary (SUPPORTED / PARTIAL / NOT_SUPPORTED / PARITY / PLATEAU / BLOCKED).

| Claim | Experiment | Effect | MDE | Sel | Compute | Repeat | Status | Limit |
|---|---|---|---|---|---|---|---|---|
| Self-written macro library compounds bounded search | E129 · OMEGA-000000? · bounded RSI | 8 → 28 → 35 → 35 sealed solves of 48; library 21 → 96; depth 1 → 8 | n/a (exact solves) | yes (sealed tasks) | controls: flat 28, compute 20, random 16, frozen 8 | 1 campaign, 1 seed | **POSITIVE_BOUNDED** | Constructed integer-rule domain; saturates at generation 2. |
| Bounded library at equal search budget beats matched depth-4 search | E202 · OMEGA-00000150 | 105 vs 61 of 144 | n/a | yes (program-disjoint) | equal candidate budget | 2 salts | **SUPPORTED** | Equal candidates, not wall-clock or energy. |
| Two-step compounding replicates on new families | E203 · OMEGA-00000153 | final 75 vs 52, but second step not supported | n/a | yes | matched | 2 salts | **NOT_SUPPORTED** | Final advantage generalizes; the per-step curve does not. |
| Four generations of compounding | E184/E185 · OMEGA-00000137 / 135 | strict 65-task set: 6 → 14 → 28 → 33 → 34 | n/a | yes (program-disjoint after audit) | 2× control weak; depth-4 search wins replay 3 | 3 replications, shared concepts | **PARTIAL (two steps)** | The 144-task headline counted 62 dev-like tasks; the strict count is two generations. |
| Improver v2 beats improver v1 at matched budget from the same start | PRS-1 I0–I4 · OMEGA-000001? | I1 inheritance 49/52 vs I0 24/28; abstraction/order/meta add nothing | n/a | yes | equal per-task budget | 2 salts | **PARTIAL (level 1 only)** | Levels 2–4 not supported; random-generalisation control at least as good. |
| Cross-lineage transfer works | XLT-1 · OMEGA-00000131 | held-out sparse effect +0.094 / −0.073; verdict NOT_SUPPORTED | 0.25 SESOI | yes | matched | 2 salts (disagree) | **NOT_SUPPORTED** | Constructed; near transfer; no cross-lineage claim. |
| Constructed precision gain transfers to real data | SIA-11R · OMEGA-00000177 | SE ratio 0.58 but selection 0.954 → 0.924; replication collapses 0.506 | n/a | real CLadder rows, read-only | n/a | 2 salts (rank 1 vs 4) | **NOT_SUPPORTED** | Real decision was already 95–100% correct; precision ≠ decision quality. |
| One shared memory makes a team beat one agent at equal experience | E419-S / E425-L / SMF | colony 40/40 vs best private 9/40, but SOLO with same total experience 40/40 | n/a | yes | equal total experience | 2 salts | **PARITY** | Memory removes the content boundary; it is not a capability multiplier. |
| Governed memory coordinates experiments across missions | E422-M · OMEGA-000000583 | coverage 240/240, needle 8/8 vs isolated 4–5/8 | n/a | yes | equal budget | 2 salts | **SUPPORTED** | Coordination, not intelligence; one agent with same memory ties. |
| Quorum attestation stops a signed lie | QMR · OMEGA-00000581 | att(k) adopts a lie iff k < m; safe quorum 6.00/6 vs borrow 3.00/6 | n/a | yes | paid reproductions | 2 salts | **SUPPORTED** | A quorum of representatives of one operator is one colluder. |
| Common-mode error is unidentifiable from labels | E372-U · OMEGA-00000407 | coherent alternative identified 11/12, truth 0/12; truthful audit rejects 12/12 | n/a | constructed | n/a | 2 salts | **SUPPORTED** | One designed alternative rule; not an optimal adversary. |
| Agreement from one shared memory is evidence | E450-N · OMEGA-00000681 | shared store: 100% agreement, 0% accepted; independent: 24.8% accepted | n/a | constructed | n/a | 2 salts | **NOT_SUPPORTED (trap)** | Agreement is only evidence when errors are independent. |
| Collective correctness under Byzantine error (scoped) | E356 · OMEGA-00000370 | colony 40/48 vs single 0/48, replicated 42/48 vs 0/48 | McNemar p 9e-13 | independent 40-row audit | equal budget | 2 salts | **SUPPORTED (scope only)** | Does not support general research superiority (E155 negative). |
| Superorganism capability in general | E155 · sealed | NOT supported | n/a | n/a | n/a | n/a | **NOT_SUPPORTED** | The name is scoped by this negative. |
| A simulated improvement procedure generalizes | FRD-1 · OMEGA-000001260 | no capability gain since CSP-2; plateau | n/a | record-level | n/a | n/a | **PLATEAU** | The docket names blocked paths rather than inventing a microcosm. |
| External: causal reasoning on CLadder v1 full set | E280 · OMEGA-00000252 | 9,934/10,560 (94.07%) vs 6,645 (62.93%), Holm p 4e-300 | paired, n=10,560 | official dataset | symbolic, 0 model calls on this track | 1 run (single preregistered) | **SUPPORTED** | Per-task CLadder rows were not stored; only aggregates + per-task ARC witnesses. Symbolic engine, not a neural model. |
| External: ARC-AGI-2 object-DSL training split | E280 | 47/1,000 (4.70%) exact; 0/120 public eval | n/a | official | 0 model calls | 1 run | **SUPPORTED (training) / NEGATIVE (public eval)** | 4.70% is far from solve; the 0/120 public result is the honest headline. |
| External: HumanEval live model | E280 | 144/156 (92.3%) single-shot Claude Haiku 4.5 | n/a | official | $0.3246, 167 calls | 1 run, halted | **PARTIAL (156/164)** | Stopped by shared-key credit exhaustion; not a full 164 result. |

## The uncomfortable summary

- The strongest replicated RSI result is **PRS-1 inheritance vs frozen** (level 1 only).
- The strongest **external** result is **CLadder v1 94.07%**; the strongest **honest negative** is **ARC-AGI-2 public eval 0/120**.
- **No claim of open-ended RSI, AGI, or superorganism capability is supported.**
- **0 external attestations.** Same team wrote tasks, evaluator and verifier.

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED.**