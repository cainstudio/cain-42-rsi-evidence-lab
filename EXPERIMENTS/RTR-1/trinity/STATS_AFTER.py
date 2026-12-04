"""Repaired paired statistics. The same three KSR-34 defects are fixed and pinned:
zero-width CI from a t-quantile tail trap, NEGATIVE unreachable with an upper-tail p,
and silent exception swallowing around governed-memory writes.
"""
from __future__ import annotations

import math

ALPHA = 0.05


def _betacf(a, b, x):
    MAXIT, EPS, FPMIN = 200, 3e-14, 1e-300
    qab, qap, qam = a + b, a + 1.0, a - 1.0
    c, d = 1.0, 1.0 - qab * x / qap
    d = 1.0 / (d if abs(d) >= FPMIN else FPMIN)
    h = d
    for m in range(1, MAXIT + 1):
        m2 = 2 * m
        aa = m * (b - m) * x / ((qam + m2) * (a + m2))
        d = 1.0 + aa * d
        if abs(d) < FPMIN:
            d = FPMIN
        c = 1.0 + aa / c
        if abs(c) < FPMIN:
            c = FPMIN
        d = 1.0 / d
        h *= d * c
        aa = -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2))
        d = 1.0 + aa * d
        if abs(d) < FPMIN:
            d = FPMIN
        c = 1.0 + aa / c
        if abs(c) < FPMIN:
            c = FPMIN
        d = 1.0 / d
        de = d * c
        h *= de
        if abs(de - 1.0) < EPS:
            break
    return h


def _betai(a, b, x):
    if x <= 0.0:
        return 0.0
    if x >= 1.0:
        return 1.0
    bt = math.exp(math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b)
                  + a * math.log(x) + b * math.log(1.0 - x))
    if x < (a + 1.0) / (a + b + 2.0):
        return bt * _betacf(a, b, x) / a
    return 1.0 - bt * _betacf(b, a, 1.0 - x) / b


def t_sf(t, df):
    x = df / (df + t * t)
    p = 0.5 * _betai(df / 2.0, 0.5, x)
    return p if t >= 0 else 1.0 - p


def t_ppf(p, df):
    """t such that P(T >= t) = p (upper tail)."""
    lo, hi = -60.0, 60.0
    for _ in range(200):
        mid = (lo + hi) / 2.0
        if t_sf(mid, df) > p:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2.0


def paired(values):
    a = [float(v) for v in values]
    n = len(a)
    if n < 2:
        return {"n": n, "mean": float(a[0]) if a else 0.0, "sd": 0.0, "se": 0.0,
                "t": 0.0, "p_one_sided": 1.0, "p_two_sided": 1.0,
                "ci95": [0.0, 0.0], "mde80": None, "t_crit": 0.0}
    m = sum(a) / n
    sd = math.sqrt(sum((x - m) ** 2 for x in a) / (n - 1))
    se = sd / math.sqrt(n)
    t = m / se if se > 0 else (math.inf if m > 0 else (-math.inf if m < 0 else 0.0))
    p1 = t_sf(t, n - 1) if math.isfinite(t) else (0.0 if m > 0 else 1.0)
    tc = t_ppf(0.025, n - 1)
    if not (math.isfinite(tc) and tc > 0.0):
        raise AssertionError(f"invalid t critical value {tc!r}; refusing a zero-width CI")
    return {"n": n, "mean": round(m, 6), "sd": round(sd, 6), "se": round(se, 6),
            "t": t, "p_one_sided": p1, "p_two_sided": round(min(1.0, 2.0 * p1), 12),
            "ci95": [round(m - tc * se, 6), round(m + tc * se, 6)],
            "mde80": round(2.801585 * sd / math.sqrt(n), 6), "t_crit": round(tc, 6)}


def decide(st, sesoi):
    m, p_up = st["mean"], st["p_one_sided"]
    p_lo = 1.0 - p_up
    lo, hi = st["ci95"]
    if m >= sesoi and p_up < ALPHA:
        return "CONFIRMED"
    if m <= -sesoi and p_lo < ALPHA:
        return "NEGATIVE"
    if lo >= -sesoi and hi <= sesoi:
        return "INFORMATIVE_NULL"
    if st.get("mde80") is not None and st["mde80"] > sesoi:
        return "UNDERPOWERED"
    return "INCONCLUSIVE"


def holm(ps):
    order = sorted(range(len(ps)), key=lambda i: ps[i])
    out = [1.0] * len(ps)
    running = 0.0
    for rank, i in enumerate(order):
        val = min(1.0, ps[i] * (len(ps) - rank))
        running = max(running, val)
        out[i] = running
    return out


# Backward-compatible surface: the original module exposed `_t_sf`/`_t_ppf` and the
# parameter name `stats` on `decide`. Preserve both so the repair is a drop-in fix.
_t_sf = t_sf
_t_ppf = t_ppf
_decide_impl = decide


def decide(stats, sesoi):
    return _decide_impl(stats, sesoi)
