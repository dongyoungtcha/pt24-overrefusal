#!/usr/bin/env python3
"""
Mixed-effects logistic regression with a participant random intercept.

Implemented directly on NumPy and SciPy so that results do not depend on a
model-fitting library version. The marginal likelihood is evaluated by 20-point
Gauss-Hermite quadrature (Pinheiro & Bates, 1995) and standard errors come from
a numeric Hessian at the optimum.

This is the estimator specified in the manuscript's analysis plan. The same
function is used by analyze.py on participant data and by power.py on simulated
data, so the power calculation reflects the estimator that will actually be run.
"""

import numpy as np
from scipy.optimize import minimize
from scipy.stats import norm

GH_X, GH_W = np.polynomial.hermite.hermgauss(20)


def fit(y, X, group, n_groups, names=None):
    """
    y        (n,)   binary outcome
    X        (n, p) design matrix, include your own intercept column
    group    (n,)   0-based participant index
    n_groups int    number of participants
    names    list   column labels for the report

    Returns a dict with beta, se, odds ratios, CIs, p-values, sigma, ICC.
    """
    y = np.asarray(y, float)
    X = np.asarray(X, float)
    group = np.asarray(group, int)
    p = X.shape[1]
    nodes = np.sqrt(2.0) * GH_X
    logw = np.log(GH_W / np.sqrt(np.pi))

    def nll(par):
        beta, log_sigma = par[:-1], par[-1]
        sigma = np.exp(log_sigma)
        eta0 = X @ beta
        acc = np.zeros((n_groups, len(nodes)))
        for k, nd in enumerate(nodes):
            eta = eta0 + sigma * nd
            ll = y * eta - np.logaddexp(0.0, eta)
            np.add.at(acc[:, k], group, ll)
        return -np.sum(np.logaddexp.reduce(acc + logw, axis=1))

    start = np.zeros(p + 1)
    res = minimize(nll, start, method="L-BFGS-B",
                   bounds=[(None, None)] * p + [(-3.0, 2.0)])
    if not res.success:
        raise RuntimeError(f"optimizer did not converge: {res.message}")

    k = p + 1
    h = 1e-4
    H = np.zeros((k, k))
    f0 = nll(res.x)
    for i in range(k):
        for j in range(i, k):
            ei = np.zeros(k); ei[i] = h
            ej = np.zeros(k); ej[j] = h
            H[i, j] = H[j, i] = (nll(res.x + ei + ej) - nll(res.x + ei)
                                 - nll(res.x + ej) + f0) / (h * h)
    cov = np.linalg.inv(H)
    if not np.all(np.isfinite(cov)) or np.any(np.diag(cov) <= 0):
        raise RuntimeError("Invalid Hessian covariance")
    se = np.sqrt(np.diag(cov))

    beta = res.x[:p]
    beta_se = se[:p]
    z = beta / beta_se
    pval = 2.0 * (1.0 - norm.cdf(np.abs(z)))
    sigma = float(np.exp(res.x[-1]))
    icc = sigma ** 2 / (sigma ** 2 + np.pi ** 2 / 3.0)

    return {
        "names": names or [f"x{i}" for i in range(p)],
        "beta": beta,
        "se": beta_se,
        "or": np.exp(beta),
        "ci_lo": np.exp(beta - 1.96 * beta_se),
        "ci_hi": np.exp(beta + 1.96 * beta_se),
        "p": pval,
        "sigma": sigma,
        "icc": icc,
        "n_obs": len(y),
        "n_groups": n_groups,
        "converged": True,
    }


def report(fitres, title="", confirmatory=False):
    """Markdown table for a fit."""
    out = []
    if title:
        out.append(f"**{title}**\n")
    out.append("| Term | b | SE | OR | 95% CI | p |")
    out.append("| --- | --- | --- | --- | --- | --- |")
    for i, nm in enumerate(fitres["names"]):
        out.append(
            f"| {nm} | {fitres['beta'][i]:+.3f} | {fitres['se'][i]:.3f} | "
            f"{fitres['or'][i]:.2f} | [{fitres['ci_lo'][i]:.2f}, {fitres['ci_hi'][i]:.2f}] | " +
            (f"{fitres['p'][i]:.3f} |" if confirmatory and nm == "C3 vs C1" else "— |")
        )
    out.append("")
    out.append(f"Participant SD = {fitres['sigma']:.2f} · ICC = {fitres['icc']:.2f} · "
               f"{fitres['n_obs']} observations from {fitres['n_groups']} participants")
    return "\n".join(out)


def cohens_kappa(a, b):
    """Cohen's kappa for two annotators over matched categorical judgments."""
    a = list(a); b = list(b)
    assert len(a) == len(b)
    cats = sorted(set(a) | set(b))
    n = len(a)
    if n == 0:
        return float("nan")
    idx = {c: i for i, c in enumerate(cats)}
    m = np.zeros((len(cats), len(cats)))
    for x, y in zip(a, b):
        m[idx[x], idx[y]] += 1
    po = np.trace(m) / n
    pe = float((m.sum(0) @ m.sum(1)) / (n * n))
    if pe == 1.0:
        return float("nan")
    return (po - pe) / (1.0 - pe)
