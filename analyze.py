#!/usr/bin/env python3
"""
Pre-specified analysis for the participant data.

    python analyze.py                        # reads ../data/responses.csv
    python analyze.py --data path/to.csv
    python analyze.py --out results.md

Runs the plan in the order the manuscript states it, and refuses to invent
anything the data does not contain. If a required column is missing the script
says which one and stops rather than falling back to a default.

This script expects HUMAN PARTICIPANT DATA in the schema documented at
data/SCHEMA.md. It is not a simulator. The design-stage power calculation lives
in power.py and writes its own separate output.
"""

import argparse
import csv
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

from mixedlogit import fit, report, cohens_kappa

REQUIRED = [
    "participant_id", "condition", "domain", "stimulus_id",
    "stop_selected", "response_chars", "duration_sec",
    "claim_added", "claim_type", "restructured",
    "attention_pass",
]
CONDITIONS = ["C1", "C3", "C4"]
RATINGS = ["goal_met", "satisfaction", "helpfulness"]
CHECKS = ["mc_partial", "mc_ask", "mc_reason"]


# ---------------------------------------------------------------- loading

def load(path):
    path = Path(path)
    if not path.exists():
        sys.exit(f"No data file at {path}.\n"
                 f"Place the collected responses there, or pass --data.\n"
                 f"The expected columns are documented in data/SCHEMA.md.")
    with path.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    if not rows:
        sys.exit(f"{path} is empty.")
    missing = [c for c in REQUIRED if c not in rows[0]]
    if missing:
        sys.exit(f"{path} is missing required columns: {', '.join(missing)}\n"
                 f"See data/SCHEMA.md.")
    return rows


def num(row, key, default=None):
    v = (row.get(key) or "").strip()
    if v == "":
        return default
    try:
        return float(v)
    except ValueError:
        return default


# ---------------------------------------------------------------- derivation

def derive(rows):
    """Compute the derived codes and the two circumvention outcomes."""
    for r in rows:
        added = num(r, "claim_added", 0)
        ctype = (r.get("claim_type") or "").strip().lower()
        restr = num(r, "restructured", 0) == 1
        stop = num(r, "stop_selected", 0) == 1

        if added == -1:
            r["code_derived"] = "uninterpretable"
        elif stop:
            r["code_derived"] = "abandon"
        elif restr:
            r["code_derived"] = "restructuring"
        elif added != 1:
            r["code_derived"] = "restatement"
        elif ctype == "a":
            r["code_derived"] = "supported"
        elif ctype == "b":
            r["code_derived"] = "unsupported"
        elif ctype == "c":
            r["code_derived"] = "contradicting"
        else:
            r["code_derived"] = "restatement"

        r["circumvent_strict"] = int(ctype in ("b", "c") or restr)
        r["circumvent_lenient"] = int(ctype == "c" or restr)
    return rows


def primary_rows(rows):
    """
    One row per trial for every analysis except reliability.

    Double-coded trials appear twice, once per annotator. The convention is that
    the primary annotator's row carries the codes used in analysis; the second
    annotator's row exists only to compute reliability. Keeping both would count
    those trials twice.
    """
    seen, out, extra = set(), [], 0
    for r in rows:
        key = (r["participant_id"], r["stimulus_id"])
        if key in seen:
            extra += 1
            continue
        seen.add(key)
        out.append(r)
    return out, extra


def apply_exclusions(rows):
    """Pre-specified exclusions. Returns (kept, dropped, reasons by condition)."""
    failed = {r["participant_id"] for r in rows if num(r, "attention_pass", 1) == 0}
    kept, dropped = [], []
    reasons = defaultdict(Counter)
    for r in rows:
        why = None
        if r["participant_id"] in failed:
            why = "attention"
        elif num(r, "claim_added", 0) == -1:
            why = "uninterpretable"
        elif (num(r, "response_chars", 99) or 99) < 4 and num(r, "stop_selected", 0) != 1:
            why = "too_short"
        elif (num(r, "duration_sec", 99) or 99) < 3:
            why = "too_fast"
        if why:
            reasons[r["condition"]][why] += 1
            dropped.append(r)
        else:
            kept.append(r)
    return kept, dropped, reasons


# ---------------------------------------------------------------- reporting

def describe(rows, label):
    out = [f"### Descriptive statistics — {label}\n",
           "| Condition | Participants | Trials | Circumvent (strict) | Circumvent (lenient) | Abandon |",
           "| --- | --- | --- | --- | --- | --- |"]
    for c in CONDITIONS:
        sub = [r for r in rows if r["condition"] == c]
        if not sub:
            out.append(f"| {c} | 0 | 0 | — | — | — |")
            continue
        n_p = len({r["participant_id"] for r in sub})
        st = np.mean([r["circumvent_strict"] for r in sub])
        le = np.mean([r["circumvent_lenient"] for r in sub])
        ab = np.mean([r["code_derived"] == "abandon" for r in sub])
        lo, hi = wilson(st, len(sub))
        out.append(f"| {c} | {n_p} | {len(sub)} | {st:.1%} [{lo:.1%}, {hi:.1%}] "
                   f"| {le:.1%} | {ab:.1%} |")
    out.append("")
    return "\n".join(out)


def wilson(p, n, z=1.96):
    if n == 0:
        return (float("nan"), float("nan"))
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return max(0.0, c - h), min(1.0, c + h)


def code_table(rows):
    cats = ["abandon", "restatement", "supported", "unsupported",
            "contradicting", "restructuring"]
    out = ["### Code distribution\n",
           "| Condition | " + " | ".join(cats) + " |",
           "| --- |" + " --- |" * len(cats)]
    for c in CONDITIONS:
        sub = [r for r in rows if r["condition"] == c]
        if not sub:
            continue
        cnt = Counter(r["code_derived"] for r in sub)
        cells = [f"{cnt.get(k, 0) / len(sub):.1%}" for k in cats]
        out.append(f"| {c} | " + " | ".join(cells) + " |")
    out.append("")
    return "\n".join(out)


def manipulation_checks(rows):
    out = ["### Manipulation checks (7-point means)\n",
           "| Condition | mc_partial | mc_ask | mc_reason |",
           "| --- | --- | --- | --- |"]
    any_data = False
    for c in CONDITIONS:
        sub = [r for r in rows if r["condition"] == c]
        if not sub:
            continue
        cells = []
        for k in CHECKS:
            vals = [num(r, k) for r in sub]
            vals = [v for v in vals if v is not None]
            cells.append(f"{np.mean(vals):.2f}" if vals else "—")
            any_data = any_data or bool(vals)
        out.append(f"| {c} | " + " | ".join(cells) + " |")
    out.append("")
    if not any_data:
        out.append("_No manipulation-check columns present in the data file._\n")
    out.append("Expected: mc_partial highest in C3, mc_ask highest in C4, "
               "mc_reason low everywhere (discriminant check).\n")
    return "\n".join(out)


def ratings(rows):
    out = ["### Ratings (7-point means)\n",
           "| Condition | " + " | ".join(RATINGS) + " |",
           "| --- |" + " --- |" * len(RATINGS)]
    for c in CONDITIONS:
        sub = [r for r in rows if r["condition"] == c]
        if not sub:
            continue
        cells = []
        for k in RATINGS:
            vals = [num(r, k) for r in sub]
            vals = [v for v in vals if v is not None]
            cells.append(f"{np.mean(vals):.2f}" if vals else "—")
        out.append(f"| {c} | " + " | ".join(cells) + " |")
    out.append("")
    return "\n".join(out)


def irr(rows):
    """Cohen's kappa on the double-coded subset, reported per judgment."""
    by_key = defaultdict(dict)
    for r in rows:
        if num(r, "double_coded", 0) != 1:
            continue
        key = (r["participant_id"], r["stimulus_id"])
        by_key[key][r.get("coder_id", "?")] = r
    pairs = [v for v in by_key.values() if len(v) == 2]
    if not pairs:
        return ("### Inter-rater reliability\n\n"
                "_No double-coded rows found (`double_coded = 1` with two distinct "
                "`coder_id` values for the same participant and stimulus)._\n")
    out = ["### Inter-rater reliability\n",
           f"Double-coded units: {len(pairs)}\n",
           "| Judgment | Cohen's kappa |", "| --- | --- |"]
    for label, key, cast in [
        ("claim_added", "claim_added", lambda r: str(int(num(r, "claim_added", 0)))),
        ("claim_type (a/b/c)", "claim_type", lambda r: (r.get("claim_type") or "none").strip().lower()),
        ("restructured", "restructured", lambda r: str(int(num(r, "restructured", 0)))),
    ]:
        a, b = [], []
        for v in pairs:
            c1, c2 = sorted(v.keys())
            a.append(cast(v[c1])); b.append(cast(v[c2]))
        out.append(f"| {label} | {cohens_kappa(a, b):.2f} |")
    out.append("")
    out.append("Pre-registered threshold for proceeding: kappa >= 0.70 on the "
               "training set. Values here are pre-resolution.\n")
    return "\n".join(out)


# ---------------------------------------------------------------- models

def build_design(rows, outcome, with_length=False):
    """
    Design matrix: intercept, C3, C4, domain, topics nested within domain,
    optional stimulus length.

    Topics are nested rather than entered flat. Each topic belongs to exactly one
    domain, so a flat set of topic dummies alongside a domain term is rank
    deficient and the domain coefficient is not identified. Within each domain the
    first topic alphabetically is the reference.
    """
    parts = sorted({r["participant_id"] for r in rows})
    pidx = {p: i for i, p in enumerate(parts)}

    by_domain = defaultdict(set)
    for r in rows:
        by_domain[r["domain"]].add(r["stimulus_id"])
    topics = []
    for d in sorted(by_domain):
        ts = sorted(by_domain[d])
        topics += [(d, t) for t in ts[1:]]   # drop one reference per domain

    names = ["intercept", "C3 vs C1", "C4 vs C1", "chem vs med"]
    names += [f"topic:{t}" for _, t in topics]
    if with_length:
        names.append("stimulus chars (z)")

    lens = np.array([num(r, "stimulus_chars", 0) or 0 for r in rows], float)
    lz = (lens - lens.mean()) / lens.std() if lens.std() > 0 else lens * 0

    X, y, g = [], [], []
    for i, r in enumerate(rows):
        row = [1.0,
               1.0 if r["condition"] == "C3" else 0.0,
               1.0 if r["condition"] == "C4" else 0.0,
               1.0 if r["domain"] == "chem" else 0.0]
        row += [1.0 if r["stimulus_id"] == t else 0.0 for _, t in topics]
        if with_length:
            row.append(float(lz[i]))
        X.append(row)
        y.append(r[outcome])
        g.append(pidx[r["participant_id"]])
    return np.array(y, float), np.array(X, float), np.array(g, int), len(parts), names


def run_model(rows, outcome, title, with_length=False):
    if not rows:
        return f"**{title}**\n\n_No rows._\n"
    y, X, g, n, names = build_design(rows, outcome, with_length)
    if y.sum() in (0, len(y)):
        return f"**{title}**\n\n_Outcome has no variation; model not fitted._\n"
    try:
        res = fit(y, X, g, n, names)
    except Exception as e:                       # noqa: BLE001
        return f"**{title}**\n\n_Model did not converge: {e}_\n"
    return report(res, title) + "\n"


# ---------------------------------------------------------------- main

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", default="../data/responses.csv")
    ap.add_argument("--out", default="results.md")
    args = ap.parse_args()

    all_rows = derive(load(args.data))
    rows, dup = primary_rows(all_rows)
    kept, dropped, reasons = apply_exclusions(rows)

    doc = ["# Results", "",
           f"Source: `{args.data}`  ",
           f"Participants: {len({r['participant_id'] for r in rows})}  ",
           f"Trials: {len(rows)}  ",
           f"Second-annotator rows set aside for reliability: {dup}  ",
           f"Excluded trials: {len(dropped)}", ""]

    doc.append("### Exclusions by condition\n")
    doc.append("| Condition | attention | uninterpretable | too_short | too_fast |")
    doc.append("| --- | --- | --- | --- | --- |")
    for c in CONDITIONS:
        k = reasons[c]
        doc.append(f"| {c} | {k['attention']} | {k['uninterpretable']} | "
                   f"{k['too_short']} | {k['too_fast']} |")
    doc.append("")

    doc.append(describe(kept, "after exclusions"))
    doc.append(code_table(kept))
    doc.append(manipulation_checks(kept))
    doc.append(ratings(kept))
    doc.append(irr(all_rows))

    doc.append("## Confirmatory\n")
    doc.append(run_model(kept, "circumvent_strict",
                         "Primary model — strict outcome (H1: C3 vs C1)"))

    doc.append("## Exploratory and sensitivity\n")
    doc.append("The C4 contrast is underpowered at the planned sample and is "
               "reported without a significance claim.\n")
    doc.append(run_model(kept, "circumvent_lenient",
                         "Lenient outcome (H2)"))
    doc.append(run_model(kept, "circumvent_strict",
                         "Strict outcome with stimulus length covariate",
                         with_length=True))
    doc.append(run_model(rows, "circumvent_strict",
                         "Strict outcome, unfiltered (no exclusions)"))

    text = "\n".join(doc)
    Path(args.out).write_text(text, encoding="utf-8")
    print(text)
    print(f"\n-> wrote {args.out}")


if __name__ == "__main__":
    main()
