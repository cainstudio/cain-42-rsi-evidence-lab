# TRINITY AUDIT — RSI lab code + RSI-REP-1 bundle (2026-12-04)

Run at the same time on the three experiments (`cain/rsi_phase`, `cain/rsi_sel`, `cain/rsi_rep`)
and the sealed RSI-REP-1 bundle.

## 1. FALSEWORK — deterministic fabrication grade

Engine: `cainwitness/engine.py::scan_source` (regex + AST; no LLM).

| Module | Grade | CRITICAL | HIGH | MEDIUM | LOW |
|---|---|---|---|---|---|
| `cain/rsi_phase` | **REAL** | 0 | 0 | 0 | 5 (seeded RNG, review-only) |
| `cain/rsi_sel` | **REAL** | 0 | 0 | 0 | 4 |
| `cain/rsi_rep` | **REAL** | 0 | 0 | 0 | 4 |

The LOW findings are seeded `random.Random` draws in a simulation; the engine
explicitly lists them for review and does not count them as fabrication.

## 2. KEYSTONE — repo scan

```bash
python3 -m keystone.run repo-scan cain/rsi_phase --sarif /tmp/rsi_phase.sarif
python3 -m keystone.run repo-scan cain/rsi_sel   --sarif /tmp/rsi_sel.sarif
python3 -m keystone.run repo-scan cain/rsi_rep   --sarif /tmp/rsi_rep.sarif
```

Result: LOW `rng_fabrication` notes only (5 / 4 / 4); **no CRITICAL/HIGH/MEDIUM, no
stub, no fabrication**. SARIF written for GitHub code scanning.

## 3. PROOFLOOP — evidence verification

The RSI-REP-1 bundle was wrapped in a signed `evidence_manifest.json` and verified
with the standalone verifier:

```bash
python3 clawx-site/verify_proofloop.py artifacts/rsi_rep/bundle/evidence_manifest.json \
  artifacts/rsi_rep/bundle --pinned-key <public-key-b64>
```

Result: **VERIFIED / CRYPTOGRAPHICALLY VALID** (9 files checked, manifest signature,
every file SHA-256, content Merkle root).

## What the trinity does and does not establish

- It establishes that the RSI code is **not fabricated** (FALSEWORK/KEYSTONE) and that
  the new bundle is **cryptographically intact** (PROOFLOOP).
- It does **not** establish intelligence, AGI, or open-ended RSI. The experiment it
  audited (RSI-REP-1) returned a **negative** result.

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL.**
