"""Practical-significance rule for beta_age (CDS 403 Group 2, slide 3).

Owner: Rawane. Save as notebooks/threshold.py so every notebook applies the same rule:
    from threshold import add_threshold_cols, verdict, pct_per_decade

|beta_age| >= 0.01 is about a 10% change in traffic per 10 years of road age (log outcome).
"""
import numpy as np
import pandas as pd

THRESHOLD = 0.01


def pct_per_decade(beta):
    """% change in AADT per 10 years of age, from a coefficient on log(1 + AADT)."""
    return 100 * (np.exp(10 * np.asarray(beta, float)) - 1)


def verdict(ci_lo, ci_hi, thr=THRESHOLD):
    """Classify a 95% CI for beta_age against the +/- thr band (slide 3 table)."""
    if pd.isna(ci_lo) or pd.isna(ci_hi):
        return "No CI available"
    if ci_lo > ci_hi:
        raise ValueError("ci_lo is larger than ci_hi: check the interval.")
    significant = ci_lo > 0 or ci_hi < 0
    if significant and (ci_lo > thr or ci_hi < -thr):
        return "Statistically significant and practically meaningful"
    if significant and ci_lo >= -thr and ci_hi <= thr:
        return "Statistically significant, but too small to matter"
    if significant:
        return "Statistically significant; size uncertain (CI crosses the threshold)"
    if ci_lo >= -thr and ci_hi <= thr:
        return "No evidence of a meaningful effect"
    return "Inconclusive (CI too wide)"


def add_threshold_cols(table, thr=THRESHOLD):
    """Add pct_per_decade and verdict to a table with columns beta_age, ci_lo, ci_hi."""
    t = table.copy()
    t["pct_per_decade"] = pct_per_decade(t["beta_age"])
    t["verdict"] = [verdict(lo, hi, thr) for lo, hi in zip(t["ci_lo"], t["ci_hi"])]
    return t


if __name__ == "__main__":   # quick self-test: python threshold.py
    demo = pd.DataFrame(dict(beta_age=[0.027, 0.004, 0.002, 0.012, 0.0],
                             ci_lo=[0.026, 0.001, -0.004, 0.006, -0.03],
                             ci_hi=[0.028, 0.007, 0.008, 0.018, 0.03]))
    print(add_threshold_cols(demo).round(4).to_string(index=False))
