# REPLICATION — one command per experiment

All three experiments are deterministic, 0 model calls, and ship their rows and verifier.

## RSI-PD-1 (compounding phase diagram)
```bash
git clone https://github.com/cainstudio/cain-42-rsi-phase-1
cd cain-42-rsi-phase-1
python3 -I verify_rsi_phase_offline.py .
# expected: ok true, 52/52; EVOLVED-FROZEN +3.40/+4.10; H4 random control NOT_SUPPORTED
```

## RSI-SEL-1 (selection under a matched budget)
```bash
git clone https://github.com/cainstudio/cain-42-rsi-sel-1
cd cain-42-rsi-sel-1
python3 -I verify_rsi_sel_offline.py .
# expected: 27/27; HELDOUT +1.40, PAIRED +1.65, HELDOUT vs DEV +1.80; VOI NOT_SUPPORTED
```

## RSI-REP-1 (representation at matched library size)
```bash
git clone https://github.com/cainstudio/cain-42-rsi-rep-1
cd cain-42-rsi-rep-1
python3 -I verify_rsi_rep_offline.py .
# expected: 31/31; CHUNK_DEV 3.80 vs PAIR_DEV 6.75 -> NOT_SUPPORTED
```

## Re-run the engine from source (not just the verifier)
The engines are in the private repo (`cain/rsi_phase`, `cain/rsi_sel`, `cain/rsi_rep`).
A replication by an outside party should clone, run the engine with a **fresh salt**,
and publish the rows. The sealed salts are in each bundle's `SALTS.json`; a replication
should use new ones.

## What counts
- A rerun of the verifier proves the record is intact, not that the claim is true.
- A rerun of the **engine** with fresh salts, published with rows, is the external
  replication requirement.
