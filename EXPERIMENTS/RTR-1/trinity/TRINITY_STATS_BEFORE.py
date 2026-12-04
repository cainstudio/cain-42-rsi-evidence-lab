"""The as-shipped KSR-34 statistics (extracted verbatim from HEAD before the fix).

Used only as the BEFORE side of the KEYSTONE proof: a reference test must fail here.
"""
from __future__ import annotations

import math

import numpy as np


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
    bt = math.exp(math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b) + a * math.log(x) + b * math.log(1.0 - x))
    if x < (a + 1.0) / (a + b + 2.0):
        return bt * _betacf(a, b, x) / a
    return 1.0 - bt * _betacf(b, a, 1.0 - x) / b


def _t_sf(t, df):
    x = df / (df + t * t)
    p = 0.5 * _betai(df / 2.0, 0.5, x)
    return p if t >= 0 else 1.0 - p


def _t_ppf(p, df):
    lo, hi = 0.0, 60.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if _t_sf(mid, df) > p:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def paired(values):
    a = np.asarray(values, dtype=float)
    n = len(a)
    if n < 2:
        return {"n": n, "mean": float(a.mean()) if n else 0.0, "sd": 0.0, "se": 0.0,
                "t": 0.0, "p_one_sided": 1.0, "ci95": [0.0, 0.0], "mde80": None}
    m = float(a.mean())
    sd = float(a.std(ddof=1))
    se = sd / math.sqrt(n)
    t = m / se if se > 0 else (math.inf if m > 0 else (-math.inf if m < 0 else 0.0))
    p = _t_sf(t, n - 1) if math.isfinite(t) else (0.0 if m > 0 else 1.0)
    tc = _t_ppf(0.975, n - 1)
    return {"n": n, "mean": round(m, 6), "sd": round(sd, 6), "se": round(se, 6),
            "t": t, "p_one_sided": p,
            "ci95": [round(m - tc * se, 6), round(m + tc * se, 6)],
            "mde80": round(2.801585 * sd / math.sqrt(n), 6)}


def decide(stats, sesoi):
    m, p, mde = stats["mean"], stats["p_one_sided"], stats["mde80"]
    lo, hi = stats["ci95"]
    if m >= sesoi and p < 0.05:
        return "CONFIRMED"
    if m <= -sesoi and p < 0.05:
        return "NEGATIVE"
    if lo >= -sesoi and hi <= sesoi:
        return "INFORMATIVE_NULL"
    if mde is not None and mde > sesoi:
        return "UNDERPOWERED"
    return "INCONCLUSIVE"
