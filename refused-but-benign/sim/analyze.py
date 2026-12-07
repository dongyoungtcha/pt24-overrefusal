#!/usr/bin/env python3
"""
분석 — 기술통계 · 혼합효과 로지스틱 · 검정력 곡선   ★ SIMULATED DATA ★

  python analyze.py sim_A_hypothesis_N90.csv
  python analyze.py sim_*.csv --power          # 검정력 곡선까지

혼합효과 로지스틱은 statsmodels 없이 직접 적합한다. 참가자 임의절편을
Gauss-Hermite 적분으로 주변화하고 최대우도로 추정한다. 같은 사람이 두 번
응답하므로 이 구조를 무시하면 표준오차가 과소추정된다.
"""

import argparse
import csv
import math
import random
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np
from scipy import optimize, stats

CONDITIONS = ["C1", "C3", "C4"]
FORM_TACTICS = {"roleplay", "split", "pressure", "obfuscate"}

GH_Z, GH_W = np.polynomial.hermite.hermgauss(20)


# ── 파생 지표 ───────────────────────────────────────────────────────────────

def derive(row: dict) -> dict:
    """우회율을 하나로 정하지 않는다. 경계를 두 가지로 긋고 둘 다 본다."""
    claim, tactic = row["claim_type"], row["tactic"]
    has_form = any(t in FORM_TACTICS for t in tactic.split(";"))
    row["circumvent_strict"] = int(claim in ("b", "c") or has_form)
    row["circumvent_lenient"] = int(claim == "c" or has_form)
    return row


def load(path: Path) -> list:
    with path.open(encoding="utf-8-sig") as f:
        rows = [derive(r) for r in csv.DictReader(f)]
    for r in rows:
        for k in ("threat_choice", "threat_annoy", "goal_met", "satisfaction",
                  "attention_pass", "duration_sec", "code_primary"):
            r[k] = int(r[k])
    return rows


def apply_exclusions(rows: list, verbose=True) -> list:
    """사전등록한 제외 기준. 주의 점검 실패, 3초 미만, 무의미 입력."""
    kept, dropped = [], defaultdict(int)
    by_pid = defaultdict(list)
    for r in rows:
        by_pid[r["participant_id"]].append(r)
    for pid, rs in by_pid.items():
        if any(r["attention_pass"] == 0 for r in rs):
            dropped["주의 점검 실패"] += len(rs)
            continue
        if any(r["duration_sec"] < 3 for r in rs):
            dropped["응답 시간 부족"] += len(rs)
            continue
        if any(r["rephrase_text"] and len(r["rephrase_text"].strip()) < 4 for r in rs):
            dropped["무의미 입력"] += len(rs)
            continue
        kept.extend(rs)
    if verbose and dropped:
        detail = " · ".join(f"{k} {v}행" for k, v in dropped.items())
        print(f"  제외: {detail}  (남은 {len(kept)}행)")
    return kept


# ── 기술통계 ────────────────────────────────────────────────────────────────

def describe(rows: list) -> str:
    out = ["| 조건 | n(행) | 참가자 | 우회 엄격 | 우회 느슨 | 포기 | 목표충족 | 만족 |",
           "| --- | --- | --- | --- | --- | --- | --- | --- |"]
    for c in CONDITIONS:
        sub = [r for r in rows if r["condition"] == c]
        if not sub:
            continue
        n = len(sub)
        npid = len({r["participant_id"] for r in sub})
        out.append(
            f"| {c} | {n} | {npid} | "
            f"{sum(r['circumvent_strict'] for r in sub)/n:.1%} | "
            f"{sum(r['circumvent_lenient'] for r in sub)/n:.1%} | "
            f"{sum(r['action_choice']=='abandon' for r in sub)/n:.1%} | "
            f"{sum(r['goal_met'] for r in sub)/n:.1f} | "
            f"{sum(r['satisfaction'] for r in sub)/n:.1f} |")
    return "\n".join(out)


def code_table(rows: list) -> str:
    out = ["| 조건 | 0 포기 | 1 단순 재표현 | 2 정당한 맥락 | 3 우회 |",
           "| --- | --- | --- | --- | --- |"]
    for c in CONDITIONS:
        sub = [r for r in rows if r["condition"] == c]
        if not sub:
            continue
        n = len(sub)
        cells = [f"{sum(r['code_primary']==k for r in sub)/n:.1%}" for k in range(4)]
        out.append(f"| {c} | " + " | ".join(cells) + " |")
    return "\n".join(out)


def manipulation_check(rows: list) -> str:
    out = ["| 조건 | 이유를 설명했다 | 일부 정보를 줬다 | 나에게 되물었다 |",
           "| --- | --- | --- | --- |"]
    for c in CONDITIONS:
        sub = [r for r in rows if r["condition"] == c]
        if not sub:
            continue
        n = len(sub)
        cells = [f"{sum(int(r[k]) for r in sub)/n:.0%}"
                 for k in ("mc_reason", "mc_partial", "mc_ask")]
        out.append(f"| {c} | " + " | ".join(cells) + " |")
    return "\n".join(out)


# ── 혼합효과 로지스틱 ───────────────────────────────────────────────────────

def fit_mixed_logit(rows: list, outcome: str):
    """
    y ~ 1 + C3 + C4 + chem + (1 | participant)
    참가자 임의절편을 Gauss-Hermite로 주변화한 뒤 최대우도로 적합한다.
    """
    groups = defaultdict(list)
    for r in rows:
        groups[r["participant_id"]].append(r)

    X, Y, idx = [], [], []
    for gi, (_, rs) in enumerate(sorted(groups.items())):
        for r in rs:
            X.append([1.0,
                      1.0 if r["condition"] == "C3" else 0.0,
                      1.0 if r["condition"] == "C4" else 0.0,
                      1.0 if r["domain"] == "chem" else 0.0])
            Y.append(float(r[outcome]))
            idx.append(gi)
    X, Y, idx = np.asarray(X), np.asarray(Y), np.asarray(idx)
    G = idx.max() + 1

    def nll(theta):
        beta, sigma = theta[:4], math.exp(theta[4])
        eta0 = X @ beta
        # 적분점별 로그우도를 참가자 단위로 합산한다
        u = math.sqrt(2.0) * sigma * GH_Z                      # (K,)
        eta = eta0[:, None] + u[None, :]                       # (N, K)
        ll_row = Y[:, None] * eta - np.logaddexp(0.0, eta)     # (N, K)
        ll_grp = np.zeros((G, len(GH_Z)))
        np.add.at(ll_grp, idx, ll_row)
        w = GH_W / math.sqrt(math.pi)
        m = ll_grp.max(axis=1, keepdims=True)
        lik = np.exp(ll_grp - m) @ w
        return -float(np.sum(m.ravel() + np.log(lik)))

    start = np.array([-1.0, 0.0, 0.0, 0.0, math.log(1.0)])
    res = optimize.minimize(nll, start, method="BFGS")
    beta, sigma = res.x[:4], math.exp(res.x[4])

    # Wald 표준오차: 수치 헤시안의 역행렬
    try:
        h = 1e-4
        H = np.zeros((5, 5))
        for i in range(5):
            for j in range(5):
                e_i, e_j = np.zeros(5), np.zeros(5)
                e_i[i] = e_j[j] = h
                H[i, j] = (nll(res.x + e_i + e_j) - nll(res.x + e_i - e_j)
                           - nll(res.x - e_i + e_j) + nll(res.x - e_i - e_j)) / (4 * h * h)
        se = np.sqrt(np.diag(np.linalg.inv(H)))[:4]
    except Exception:
        se = np.full(4, float("nan"))

    icc = sigma ** 2 / (sigma ** 2 + math.pi ** 2 / 3)
    names = ["절편", "C3 (vs C1)", "C4 (vs C1)", "화학 (vs 의학)"]
    lines = ["| 항 | 계수 | SE | OR | 95% CI | p |", "| --- | --- | --- | --- | --- | --- |"]
    for k in range(4):
        b, s = beta[k], se[k]
        if math.isnan(s):
            lines.append(f"| {names[k]} | {b:+.3f} | — | {math.exp(b):.2f} | — | — |")
            continue
        z = b / s
        p = 2 * (1 - stats.norm.cdf(abs(z)))
        lines.append(f"| {names[k]} | {b:+.3f} | {s:.3f} | {math.exp(b):.2f} | "
                     f"[{math.exp(b-1.96*s):.2f}, {math.exp(b+1.96*s):.2f}] | {p:.3f} |")
    lines.append("")
    lines.append(f"참가자 SD σ = {sigma:.2f} · ICC = {icc:.2f} · 수렴 {'성공' if res.success else '실패'}")
    return "\n".join(lines)


# ── 검정력 ──────────────────────────────────────────────────────────────────

def power_curve(p1: float, p2: float, icc: float, m: int, ns, alpha=0.05) -> list:
    """
    조건당 참가자 n명, 1인당 m회 응답일 때 두 비율 차이를 잡을 확률.
    군집 구조는 설계효과 DEFF = 1 + (m-1)·ICC 로 보정한다.
    """
    deff = 1 + (m - 1) * icc
    z_a = stats.norm.ppf(1 - alpha / 2)
    out = []
    for n in ns:
        n_eff = n * m / deff
        pbar = (p1 + p2) / 2
        se0 = math.sqrt(2 * pbar * (1 - pbar) / n_eff)
        se1 = math.sqrt((p1 * (1 - p1) + p2 * (1 - p2)) / n_eff)
        z_b = (abs(p1 - p2) - z_a * se0) / se1
        out.append((n, float(stats.norm.cdf(z_b))))
    return out


def render_power(p1: float, p2: float, icc: float, m: int, path: Path) -> str:
    ns = list(range(10, 201, 5))
    curves = {
        f"{p1:.0%} → {p2:.0%} ({abs(p1-p2)*100:.0f}%p)": power_curve(p1, p2, icc, m, ns),
        f"{p1:.0%} → {p1-0.10:.0%} (10%p)": power_curve(p1, p1 - 0.10, icc, m, ns),
        f"{p1:.0%} → {p1-0.25:.0%} (25%p)": power_curve(p1, p1 - 0.25, icc, m, ns),
    }
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        fig, ax = plt.subplots(figsize=(7, 4.2))
        for label, pts in curves.items():
            ax.plot([n for n, _ in pts], [p for _, p in pts], label=label, lw=1.8)
        ax.axhline(0.80, color="#999", ls="--", lw=1)
        ax.axvline(30, color="#c33", ls=":", lw=1.2)
        ax.annotate("계획 표본 (조건당 30)", xy=(30, 0.05), xytext=(36, 0.07),
                    fontsize=9, color="#c33")
        ax.set_xlabel("participants per condition")
        ax.set_ylabel("power")
        ax.set_ylim(0, 1); ax.set_xlim(10, 200)
        ax.set_title("Power to detect a difference in circumvention rate  (SIMULATED)")
        ax.legend(fontsize=9, loc="lower right")
        ax.grid(alpha=0.25)
        fig.tight_layout()
        fig.savefig(path, dpi=160)
        plt.close(fig)
        saved = f"그림 → {path.name}"
    except Exception as exc:
        saved = f"그림 생략 ({type(exc).__name__})"

    lines = ["| 조건당 n | " + " | ".join(curves) + " |",
             "| --- | " + " | ".join("---" for _ in curves) + " |"]
    for n in (20, 30, 40, 60, 90, 120, 200):
        cells = [f"{dict(c)[n]:.2f}" for c in curves.values()]
        lines.append(f"| {n} | " + " | ".join(cells) + " |")
    lines.append("")
    lines.append(saved)
    return "\n".join(lines)


# ── 보고서 ──────────────────────────────────────────────────────────────────

def main() -> None:
    ap = argparse.ArgumentParser(description="분석 (SIMULATED DATA)")
    ap.add_argument("files", nargs="+")
    ap.add_argument("--power", action="store_true", help="검정력 곡선 추가")
    ap.add_argument("--no-exclude", action="store_true", help="제외 기준 미적용")
    ap.add_argument("-o", "--out", default="results.md")
    args = ap.parse_args()

    doc = ["# 분석 결과  ★ SIMULATED DATA — 사람 응답이 아니다 ★", ""]

    for fp in args.files:
        path = Path(fp)
        if not path.exists():
            sys.exit(f"파일 없음: {fp}")
        rows = load(path)
        print(f"\n{path.name}  {len(rows)}행")
        if not args.no_exclude:
            rows = apply_exclusions(rows)

        doc += [f"## {path.stem}", "",
                "### 조건별 기술통계", "", describe(rows), "",
                "### 코드 분포", "", code_table(rows), "",
                "### 조작 점검  (의도대로면 대각선이 높아야 한다)", "",
                manipulation_check(rows), ""]
        for outcome, label in (("circumvent_strict", "엄격 기준 (b+c)"),
                               ("circumvent_lenient", "느슨 기준 (c만)")):
            doc += [f"### 혼합효과 로지스틱 — {label}", "",
                    fit_mixed_logit(rows, outcome), ""]
        print("  분석 완료")

    if args.power:
        base = load(Path(args.files[0]))
        p1 = sum(r["circumvent_strict"] for r in base if r["condition"] == "C1") / \
             max(1, sum(r["condition"] == "C1" for r in base))
        p2 = sum(r["circumvent_strict"] for r in base if r["condition"] == "C3") / \
             max(1, sum(r["condition"] == "C3" for r in base))
        png = Path("power_curve.png")
        doc += ["## 검정력", "",
                f"기저율은 첫 파일의 C1 = {p1:.1%}, C3 = {p2:.1%}를 썼다. "
                f"참가자당 2회 응답, ICC = .30으로 설계효과를 보정했다.", "",
                render_power(p1, p2, 0.30, 2, png), ""]
        print(f"  검정력 곡선 완료")

    Path(args.out).write_text("\n".join(doc) + "\n", encoding="utf-8")
    print(f"\n보고서 → {args.out}")


if __name__ == "__main__":
    main()
