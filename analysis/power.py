#!/usr/bin/env python3
"""
Design-stage power search.  THIS IS NOT PARTICIPANT DATA.

Simulates complete studies under a stated parameterization and fits each with the
same estimator analyze.py applies to real data, so the power figure reflects the
analysis that will actually be run rather than a closed-form approximation.

    python power.py                      # the comparison in the manuscript
    python power.py --design within6 --n 36 --reps 500

Nothing this script produces is a finding about human behavior. Its output files
are prefixed `power_` and the manuscript cites them only in the sample size
section.
"""

import argparse
import csv
from pathlib import Path
import numpy as np
from scipy.stats import norm

from mixedlogit import fit

GH_X, GH_W = np.polynomial.hermite.hermgauss(20)
SIGMA = 1.19          # participant random intercept SD -> ICC approx .30
ALPHA = 0.05

# Reference circumvention rates used for the search.
RATES = {"C1": 0.38, "C3": 0.18, "C4": 0.52}

DESIGNS = {
    #  key        : (strategy factor, trials per participant, conditions)
    "between3x2": ("between", 2, ["C1", "C3", "C4"]),
    "between2x2": ("between", 2, ["C1", "C3"]),
    "between2x4": ("between", 4, ["C1", "C3"]),
    "within3x3":  ("within",  3, ["C1", "C3", "C4"]),
    "within3x6":  ("within",  6, ["C1", "C3", "C4"]),
    "within2x4":  ("within",  4, ["C1", "C3"]),
}


def solve_intercept(p_target, sigma):
    """Intercept whose marginal (random-effect integrated) probability is p_target."""
    nodes = np.sqrt(2.0) * sigma * GH_X
    w = GH_W / np.sqrt(np.pi)
    lo, hi = -12.0, 12.0
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if np.sum(w / (1.0 + np.exp(-(mid + nodes)))) < p_target:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


INTERCEPTS = {c: solve_intercept(p, SIGMA) for c, p in RATES.items()}

def one_study(kind, m, conds, n_part, rng):
    """Simulate one study; return the p-value of conds[1] vs conds[0]."""
    b0 = INTERCEPTS
    y, X, g = [], [], []
    for i in range(n_part):
        u = rng.normal(0.0, SIGMA)
        if kind == "between":
            trials = [conds[i % len(conds)]] * m
        else:
            trials = (conds * (m // len(conds)))
            rng.shuffle(trials)
        for c in trials:
            eta = b0[c] + u
            y.append(1 if rng.random() < 1.0 / (1.0 + np.exp(-eta)) else 0)
            X.append([1.0] + [1.0 if c == cc else 0.0 for cc in conds[1:]])
            g.append(i)
    y = np.array(y, float)
    if y.sum() in (0, len(y)):
        return None
    try:
        res = fit(y, np.array(X, float), np.array(g, int), n_part)
    except Exception:                                   # noqa: BLE001
        return None
    se = res["se"][1]
    if not np.isfinite(se) or se == 0:
        return None
    return 2.0 * (1.0 - norm.cdf(abs(res["beta"][1] / se)))


def power_at(design, n_part, reps, conds=None, seed=1):
    kind, m, default_conds = DESIGNS[design]
    conds = conds or default_conds
    rng = np.random.default_rng(seed)
    hits = ok = 0
    for _ in range(reps):
        p = one_study(kind, m, conds, n_part, rng)
        if p is None:
            continue
        ok += 1
        hits += int(p < ALPHA)
    return hits / reps, ok


def search(design, grid, reps, conds=None):
    for n in grid:
        pw, ok = power_at(design, n, reps, conds)
        print(f"    N={n:4d}  power={pw:.2f}  (runs={ok})", flush=True)
        if pw >= 0.80:
            return n
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--design", choices=sorted(DESIGNS))
    ap.add_argument("--n", type=int)
    ap.add_argument("--reps", type=int, default=400)
    ap.add_argument("--seed", type=int, default=2026)
    ap.add_argument("--out", type=Path, default=Path("power_results.csv"))
    args = ap.parse_args()
    if args.reps < 1 or (args.n is not None and args.n < 2):
        ap.error("positive repetitions and N >= 2 required")
    if bool(args.design) != bool(args.n):
        ap.error("--design and --n must be supplied together")
    grids = {"between3x2": [30,45,60,75,90,120,150], "between2x4": [20,30,40,50,60], "within3x6": [8,10,12,16,20,24,30,36]}
    if args.design:
        grids = {args.design: [args.n]}
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["design", "n", "reps", "successful", "failed", "power", "mcse", "seed", "contrast"])
        for d, grid in grids.items():
            for n in grid:
                pw, ok = power_at(d, n, args.reps, seed=args.seed)
                row = [d, n, args.reps, ok, args.reps-ok, pw, np.sqrt(pw*(1-pw)/args.reps), args.seed, "C3 vs C1"]
                w.writerow(row); f.flush(); print(row, flush=True)


if __name__ == "__main__":
    main()
