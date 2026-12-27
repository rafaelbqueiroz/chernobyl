"""Conditional two-sided test for independent Poisson counts, equal person-time."""
import csv
from pathlib import Path

from scipy.optimize import brentq
from scipy.stats import binom

ALPHA = 0.05
TARGET = 0.80
TOTALS = (1000, 10000, 100000, 1000000, 10000000)
RATIOS = (1.0, 1.0001, 1.001, 1.01, 1.05, 1.10)


def cutoff(n):
    """Largest lower-tail rejection count, or -1 if rejection is impossible."""
    if not isinstance(n, int) or n < 1:
        raise ValueError("n must be a positive integer")
    k = int(binom.ppf(ALPHA / 2, n, 0.5))
    return k - int(binom.cdf(k, n, 0.5) > ALPHA / 2)


def power(n, rr):
    if not 0 < rr < float("inf"):
        raise ValueError("rate ratio must be finite and positive")
    k = cutoff(n)
    p = rr / (1 + rr)
    return float(binom.cdf(k, n, p) + binom.sf(n - k - 1, n, p))


def detectable(n):
    if cutoff(n) < 0:
        raise ValueError("no rejection region at this event count")
    upper = 2.0
    while power(n, upper) < TARGET:
        upper *= 2
    return brentq(lambda ratio: power(n, ratio) - TARGET, 1, upper)


def write(path):
    with Path(path).open("w", encoding="utf-8", newline="") as out:
        rows = csv.writer(out, lineterminator="\n")
        rows.writerow(["synthetic_total_events", "rate_ratio", "rejection_probability",
                       "minimum_rr_80pct", "lower_inclusive", "upper_inclusive"])
        for n in TOTALS:
            threshold = detectable(n)
            k = cutoff(n)
            for rr in RATIOS:
                rows.writerow([n, rr, f"{power(n, rr):.9f}", f"{threshold:.9f}", k, n-k])


if __name__ == "__main__":
    write(Path(__file__).with_name("power.csv"))
