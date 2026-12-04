# PER-TASK ROWS ARE MANDATORY

A benchmark total without rows is not a claim a reviewer can check. From this point,
every benchmark repo must ship row-level results.

## Required schema (JSONL)
```json
{"task_id":"...","split":"train|public_eval","query_type":"ate","rung":2,
 "expected":"...","predicted":"...","correct":true,"latency_ms":0,
 "engine_sha256":"...","harness_sha256":"..."}
```

## Rules
1. One row per task, no aggregation-only files.
2. `engine_sha256` and `harness_sha256` on every row.
3. A summary file may exist, but it must be derivable from the rows.
4. A failed or skipped task is a row with `correct:false` and a reason.
5. E280's CLadder report is the counter-example: aggregate only. It is labelled as
   such in `CLAIMS-EVIDENCE-MATRIX.md` and `RESULTS.md`.

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL.**
