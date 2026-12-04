# METHODS — how this lab decides what counts

## The audit schema (2026 RSI literature)

| Code | Question | What counts |
|---|---|---|
| C1 | Product gain | evaluation on tasks unused for selection |
| C2 | Accumulation | gains persist across generations |
| C3 | Repeatability | two or more audited reruns of the loop |
| C4 | Improver gain | earlier vs later improver from identical starting artifacts at a matched budget |
| A2 | Selection independence | held-out tasks, fresh salts |
| A4 | Matched resources | equal compute, equal experience, or an explicit control |

## Controls that must appear

- **Compute control:** k rounds vs one round with k× compute.
- **Random-generalisation control:** a random change of the same size.
- **No-memory / isolated control.**
- **Frozen parent** and **restart**.
- **Retention:** re-run tasks the earlier version solved.
- **Evaluator independence:** the evaluator lives outside the editable boundary.

## The MDE gate

No MDE → no seal. Every contrast reports the paired unit, the effect, the 95% CI, the
MDE at the planned n, and the n required for 80% power. RSD-1 found 80% of this lab's
50 contrasts were underpowered to detect 5 points (median MDE 16.4 points); the gate
exists because of that.

## Verdict vocabulary

`SUPPORTED`, `SUPPORTED_EXTERNAL`, `PARTIAL`, `PARITY`, `PLATEAU`, `NOT_SUPPORTED`,
`UNDERPOWERED`, `BLOCKED`. A negative is a result.

## What is never done

No relabelling a failed gate; no deleting a run; no post-hoc change to the endpoint
without an errata; no claim from a single run.
