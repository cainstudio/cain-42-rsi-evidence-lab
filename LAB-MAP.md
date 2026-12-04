# LAB MAP — every directory explained

```
RSI-LAB.md                 the entry point and the four reading paths
CATALOG.md / .json         669 sealed studies, one row each
CLAIMS-EVIDENCE-MATRIX.md  18 headline claims against the 2026 audit schema
EVAL-CARDS/                one card per decisive claim
BENCHMARKS/E280/           the external-benchmark run (CLadder, ARC, HumanEval)
BENCHMARKS/E161/           the full-scale study whose replication failed
NEGATIVES.md               140 sealed negatives
DEEP-DIVE-NUGGETS.md       12 buried results worth surfacing
METHODS.md                 the audit schema, controls and the MDE gate
RERUN-PROTOCOL.md          13 rules a rerun must satisfy
RERUN-PACKET.md            what an external CLadder rerun needs
PER-TASK-ROWS.md           the row schema a benchmark must ship
SUBMIT.md                  leaderboard packet (not submitted)
SYSTEM-CARD.md             scope, out-of-scope use, failure modes
RETRACTIONS.md             every correction, kept visible
COMPUTE-LEDGER.csv         compute and money per run
GLOSSARY.md                terms, controls, failure modes
TOURS/                     guided paths: 10m, 1h, 1d, deep
STUDY-TEMPLATE/            preregistration and eval-card templates
scripts/build_catalog.py   regenerate the catalog from the sealed snapshots
```

## Where the raw evidence lives

The lab indexes; the bundles live in **`cainstudio/Cain-42`**:

- `artifacts/<study>/` — rows, manifests, Merkle roots, verifiers
- `artifacts/<study>/bundle/` — the sealed bundle
- `clawx-site/evidence/<bundle>/` — public copy
- `platform-gateway/frontend/<id>-snapshot.json` — served snapshot

Every path in `CATALOG.md` is a repository path in `Cain-42`.
