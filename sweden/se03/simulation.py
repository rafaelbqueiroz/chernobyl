"""SE03. Fixed design on archived SE01 inputs. Later counts are generated."""

import csv
import sys
from pathlib import Path
import numpy as np
from scipy.special import gammaincinv
from scipy.stats import binom

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent / "se02"))
import model as base

HIGH = [21, 22, 24]
LOW = [1, 5, 6, 7, 8, 10, 12, 13, 14, 17, 18, 20, 25]
H = len(HIGH)
N = 5000
GRID = [1, 2, 5, 10, 15, 20, 30]
WINDOWS = [(0, 10), (10, 20), (20, 32)]
SCENARIOS = ["flat", "continue", "slow", "return", "fixed"]
METHODS = ["did", "bayes", "ridge"]


def write(name, header, rows):
    with (ROOT / name).open("w") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header.split())
        for row in rows:
            w.writerow(
                [
                    round(float(v), 6) if isinstance(v, (float, np.floating)) else v
                    for v in row
                ]
            )


def inputs(k):
    ids, n, p = base.data()
    ix = [ids.index(c) for c in HIGH + LOW]
    e = p @ (n[:, :k].sum((0, 1)) / p[:, :k].sum((0, 1)))
    return n[ix].sum(2), e[ix], base.adjacency(ids)[np.ix_(ix, ix)]


def bayes_map(e, a, k):
    m, t = e.shape
    x = np.arange(t) - (k - 1) / 2
    cov = np.linalg.inv(np.eye(m) + np.diag(a.sum(1)) - a)
    r = 0.5 * (cov / np.sqrt(np.outer(cov.diagonal(), cov.diagonal())) + np.eye(m))
    v = np.kron(r, 0.20**2 * np.ones((t, t)) + 0.015**2 * np.outer(x, x))
    v += np.kron(np.ones((m, m)), 0.15**2 * np.eye(t)) + np.diag(1 / e.ravel())
    hidden = np.arange(m * t).reshape(m, t)[:H, k:].ravel()
    obs = np.setdiff1d(np.arange(m * t), hidden)
    return obs, np.linalg.solve(v[np.ix_(obs, obs)], v[np.ix_(obs, hidden)])


def predict(y, e, k, bmap):
    z = y / e
    d = z[:, H:]
    x = np.arange(e.shape[1]) - (k - 1) / 2
    rest = y[:, H:].sum(1, keepdims=True) / e[H:].sum(0)
    gap = z[:, :H, :k] - rest[:, :, :k]
    did = (
        rest[:, :, k:]
        + gap.mean(2, keepdims=True)
        + (gap @ x[:k])[:, :, None] * x[k:] / (x[:k] @ x[:k])
    )
    obs, b = bmap
    bayes = 1 + ((z.reshape(len(z), -1)[:, obs] - 1) @ b).reshape(len(z), H, -1)
    center = d.mean(1, keepdims=True)
    u = d - center
    u = u - u[:, :, :k].mean(2, keepdims=True)
    delta = z[:, :H, :k] - center[:, :, :k]
    pre = u[:, :, :k]
    weights = np.linalg.solve(
        pre @ pre.transpose(0, 2, 1) + 4 * np.eye(len(LOW)),
        pre @ (delta - delta.mean(2, keepdims=True)).transpose(0, 2, 1),
    )
    sc = (
        center[:, :, k:]
        + delta.mean(2, keepdims=True)
        + weights.transpose(0, 2, 1) @ u[:, :, k:]
    )
    return np.maximum(0, np.stack([did, bayes, sc])) * e[:H, k:]


def clock(k, t, scenario):
    x = np.arange(t) - (k - 1) / 2
    h = np.arange(1, t - k + 1)
    if scenario == "flat":
        return np.zeros(t)
    if scenario == "slow":
        x[k:] = x[k - 1] + 8 * (1 - np.exp(-h / 8))
    if scenario == "return":
        x[k:] = x[k - 1] * np.exp(-h / 8)
    return x


def draw(e, k, level, bmap, scenario, seed):
    rng = np.random.default_rng(seed)
    slopes = rng.normal(0, 0.02, (N, len(level), 1))
    if scenario == "fixed":
        rows = csv.DictReader(
            (ROOT.parent / "se02/slopes.csv").read_text().splitlines()
        )
        slope = {int(r["county"]): float(r["log_slope"]) for r in rows}
        slopes = np.array([slope[c] for c in HIGH + LOW])[None, :, None]
    mu = e * level[:, None] * np.exp(slopes * clock(k, e.shape[1], scenario))
    if len(mu) == 1:
        mu = np.broadcast_to(mu, (N, *e.shape))
    y = rng.poisson(mu)
    return y[:, :H, k:].sum(1), predict(y, e, k, bmap).sum(2), mu[:, :H, k:].sum(1)


def critical(err):
    return np.sort(abs(err), axis=1)[:, int(np.ceil((N + 1) * (1 - 0.05 / 3))) - 1]


def placebo():
    y, e, a = inputs(8)
    b = bayes_map(e, a, 8)
    level = (y[:, :8].sum(1) + 10) / (e[:, :8].sum(1) + 10)
    actual, est, _ = draw(e, 8, level, b, "flat", 3080)
    limit = critical((actual - est).sum(2))
    gap = (y[:H, 8:].sum() - predict(y[None], e, 8, b).sum((2, 3)))[:, 0]
    scale = e[:H, 8:].sum()
    write(
        "placebo.csv",
        "method gap_ratio limit_ratio covered",
        [
            [m, g / scale, l / scale, int(abs(g) <= l)]
            for m, g, l in zip(METHODS, gap, limit)
        ],
    )


def thresholds(err, limit, active, uniform):
    # First extra Poisson event that crosses the positive critical boundary.
    needed = np.floor(limit[:, None] - err).astype(int) + 1
    arrival = gammaincinv(np.maximum(needed, 1), uniform)
    return np.where(needed <= 0, 0, 100 * arrival / active)


def run():
    placebo()
    y, pre, a = inputs(16)
    level = (y.sum(1) + 10) / (pre.sum(1) + 10)
    e = np.repeat(pre.mean(1, keepdims=True), 48, axis=1)
    bmap = bayes_map(e, a, 16)
    obs, pred, _ = draw(e, 16, level, bmap, "flat", 3100)
    limits = [critical((obs[:, i:j] - pred[:, :, i:j]).sum(2)) for i, j in WINDOWS]
    null = []
    power = []
    precision = []
    for s, scenario in enumerate(SCENARIOS):
        obs, pred, mu = draw(e, 16, level, bmap, scenario, 3101 + s)
        errors = [(obs[:, i:j] - pred[:, :, i:j]).sum(2) for i, j in WINDOWS]
        flags = np.stack([abs(err) > lim[:, None] for err, lim in zip(errors, limits)])
        family = flags.any(0).mean(1)
        rng = np.random.default_rng(3201 + s)
        for w, (i, j) in enumerate(WINDOWS):
            period = f"{1986+i}-{1985+j}"
            scale = e[:H, 16 + i : 16 + j].sum()
            for m, method in enumerate(METHODS):
                null.append(
                    [
                        scenario,
                        method,
                        period,
                        limits[w][m] / scale,
                        errors[w][m].mean() / scale,
                        flags[w, m].mean(),
                        family[m],
                    ]
                )
            for lag in (0, 5, 10):
                if lag >= j:
                    continue
                active = mu[:, max(i, lag) : j].sum(1)
                th = thresholds(errors[w], limits[w], active, rng.random(N))
                if not np.isfinite(th).all():
                    raise ValueError("Invalid threshold")
                for m, method in enumerate(METHODS):
                    q = np.sort(th[m])
                    for target in (0.8, 0.9):
                        lo, hi = binom.interval(0.95, N, target)
                        precision.append(
                            [
                                scenario,
                                method,
                                period,
                                lag,
                                target,
                                q[int(lo) - 1],
                                q[int(hi)],
                            ]
                        )
                    power.append(
                        [
                            scenario,
                            method,
                            period,
                            lag,
                            int(family[m] <= 0.075),
                            *[np.mean(q <= v) for v in GRID],
                            *[q[int(N * p) - 1] for p in (0.80, 0.90)],
                        ]
                    )
    write(
        "precision.csv",
        "scenario method window lag target lower_mc95_pct upper_mc95_pct",
        precision,
    )
    write("null.csv", "scenario method window half_width bias fpr family_fpr", null)
    write(
        "power.csv",
        "scenario method window lag family_pass "
        + " ".join("power" + str(v) for v in GRID)
        + " mde80_pct mde90_pct",
        power,
    )


if __name__ == "__main__":
    run()
