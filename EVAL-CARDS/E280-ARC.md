# Eval Card — ARC-AGI-2 (1,120)

- **Claim:** an object-centric DSL solves some ARC-AGI-2 training tasks without a neural model.
- **Experiment:** E280, official dataset.
- **Effect:** 47/1,000 training (4.70%), every solved witness re-executed offline; **0/120 public evaluation**.
- **Selection-independent:** yes — official split.
- **Matched comparison:** null baseline (0).
- **Repeat:** one run.
- **Falsifier:** a solved witness that does not reproduce its test output; the 47 witnesses ship with programs and inputs.
- **Limit:** 4.70% is far from solve; the public-eval **0/120** is the honest headline, not a footnote.
- **Status:** SUPPORTED (training) / NEGATIVE (public eval).
