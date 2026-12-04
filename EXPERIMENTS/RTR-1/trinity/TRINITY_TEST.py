"""Reference test for the RSI statistics repair.

On the BEFORE module (as shipped in KSR-34) this test must FAIL:
  * every 95% CI has zero width;
  * a large negative effect is mislabelled (NEGATIVE is unreachable).
On the AFTER module it must PASS. The test is independent of the study: it asserts the
statistical contract, not any study's result.
"""
from __future__ import annotations

import importlib.util
import os
import sys


def load():
    p = os.environ["STATS_MOD"]
    spec = importlib.util.spec_from_file_location("statsmod", p)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def main() -> int:
    m = load()
    vals = [0.30, 0.28, 0.34, 0.31, 0.29, 0.33, 0.27, 0.32]
    st = m.paired(vals)
    lo, hi = st["ci95"]
    assert hi > lo, f"CI has zero width: {st['ci95']}"
    assert hi - lo > 0.01, f"CI is implausibly narrow: {st['ci95']}"
    neg = m.paired([-0.30, -0.28, -0.34, -0.31, -0.29, -0.33, -0.27, -0.32])
    assert m.decide(neg, 0.10) == "NEGATIVE", f"negative effect mislabelled: {m.decide(neg, 0.10)}"
    pos = m.paired(vals)
    assert m.decide(pos, 0.10) == "CONFIRMED", f"positive effect mislabelled: {m.decide(pos, 0.10)}"
    print("STATS CONTRACT OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
