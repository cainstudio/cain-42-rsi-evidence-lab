# Eval Card — HumanEval (live model)

- **Claim:** a frontier model solves HumanEval single-shot under a budgeted harness.
- **Experiment:** E280, live Anthropic Claude Haiku 4.5, 167 calls, $0.3246.
- **Effect:** 144/156 (92.3%) single-shot; stopped at 156/164 by shared-key credit exhaustion.
- **Selection-independent:** yes — official tasks.
- **Matched comparison:** n/a.
- **Repeat:** one run.
- **Falsifier:** a rerun on the full 164 that falls materially below 92.3%.
- **Limit:** **partial** (156/164), not a complete benchmark result. Must never be cited as 164/164.
- **Status:** PARTIAL.
