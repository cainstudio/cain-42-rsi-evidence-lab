# READING LIST — the 2026 RSI literature, and what this lab does about it

| Paper | What it demands | What this lab has |
|---|---|---|
| *Auditing the Product, Not the Recursion* (arXiv 2610.27610) | separate product/process claims; selection-independent evaluation; ≥2 reruns; same-start improver comparison at matched budget | `CLAIMS-EVIDENCE-MATRIX.md`, `RERUN-PROTOCOL.md`; PRS-1 same-start; 4/26-level comparison still thin |
| *Beneath the Surface* (arXiv 2611.07624) | preservation-aware evaluation; highest score ≠ largest improvement | `EVAL-CARDS/`; E427-L/E429-R/EVG retention |
| *Trustworthy RSI* (arXiv 2610.35193) | update/successor-level evidence; recovery; independent evaluator | E310–E317 auditor line; `RERUN-PACKET.md`; independent evaluator still missing |
| *Darwin Gödel Machine* (arXiv 2505.22954) | open-ended archive, self-modification, benchmark evidence | KSR/PRS lines; archive-style lineage; no SWE-bench run |
| *SelfImprove-Bench* (arXiv 2611.02797) | generalization ladder G0–G4 | transfer arms (XLT-1, ORG-2, SIA-11R) |
| *AI4AI-Bench* (arXiv 2608.20318) | algorithmic-level improvement, clean-start scoring | not attempted |
| Intelligence Research Project (Sep 2026) | controls for compute, co-design, comparator, selective reporting | controls in E130/PRS-1/SYNTH; `NEGATIVES.md`, `RETRACTIONS.md` |
| Arize, *self-improving agents* (Aug 2026) | target cases, repeats, held-out, regression, independent evaluator | target cases + held-out + regression; independent evaluator missing |

## The two gaps this lab states openly
1. **No independent evaluator** outside this team.
2. **No official leaderboard submission** (ARC public eval 0/120; HumanEval partial).
