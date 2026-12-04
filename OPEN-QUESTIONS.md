# OPEN QUESTIONS — the frontier, as measured here

Each question names the experiments that speak to it and the current answer.

## 1. Does compounding continue past two steps?
**No, in this record.** E183–E185: strict 65-task set 6 → 14 → 28 → 33 → 34 (two
steps). E201: two-step supported, H3 not. E203: second step not supported on new
families. KSR-34: recursive compounding not supported. FRD-1: plateau.

## 2. Does the improvement process itself improve, at a matched budget?
**Only level 1.** PRS-1: I0 24/28 → I1 49/52; random-generalisation control 54/51.
Abstraction, ordering and meta add nothing. META-1: one meta-step, then a plateau.

## 3. Can a colony beat an equal-experience single agent?
**Not on capability.** E425-L parity 3/3; SMF SOLO 72/72; E422-M one agent 8/8.
The content exception is real (E420-M +0.25) and the ensemble gain is small and
costly (PRSI +0.042 with a false-accept cost).

## 4. Does a constructed gain transfer to a real benchmark?
**Rarely.** SIA-11R: constructed precision gain did not transfer (selection 0.954 →
0.924; replication 0.506). XLT-1: cross-lineage transfer negative. E280 is the
external line: CLadder 94.07%, ARC-AGI-2 47/1,000 training and **0/120 public**.

## 5. Does the line beat the strongest non-recursive control?
**Not on sealed endpoints.** CEIL-1: 0/4 sealed studies beat the strongest control;
1/8 against weaker controls; 6 underpowered. It does clear more compute.

## 6. Is common-mode error identifiable?
**No.** E372-U: a coherent alternative rule is identified 11/12, the truth 0/12; a
truthful audit rejects it 12/12. Independence must come from outside the labels.

## 7. Can a certificate be sound under a fallible auditor?
**Only with an independent majority.** E306 certificate sound under truthful audit;
E310 a shared auditor forges it; E311 the overlap curve; E312 the corruption budget;
E317 the hitting number; E324 fractional audit.

## 8. Does governed memory survive churn, restart and partition?
**Partly.** E427-L loss follows content; E429-R rebuild from contributors; E438-C
two-host replica; E419-S/SMF parity; QMR quorum attestation; GBD/QRG registries.

## The honest summary
The record answers "can verified reuse improve bounded search and coordination?" with
a qualified yes, and "does it compound into general intelligence?" with no.
