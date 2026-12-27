"""SE02. Inputs are archived baseline and administrative adjacency only."""

import csv
import hashlib
from pathlib import Path
import numpy as np
from scipy.special import softmax
from scipy.stats import norm, chi2
from scipy.optimize import brentq
from scipy.sparse.csgraph import connected_components

HERE = Path(__file__).parent
PARENT = HERE.parent
METHODS = ["trend_did", "ridge_sc", "spacetime"]
T = np.arange(16, dtype=float) - 3.5


def data():
    path = PARENT / "baseline.csv"
    if (
        hashlib.sha256(path.read_bytes()).hexdigest()
        != "8722180285f119d955511d1f7896b6ca6660cd8a128937a58318837e1b90a1c6"
    ):
        raise ValueError("Unexpected input")
    rows = list(csv.DictReader(path.read_text().splitlines()))
    ids = sorted({int(r["county"]) for r in rows})
    if {int(r["year"]) for r in rows} != set(range(1970, 1986)):
        raise ValueError("Outside baseline")
    n, p = [
        np.array([float(r[k]) for r in rows]).reshape(21, 16, 36)
        for k in ("count", "estimated_person_years")
    ]
    return ids, n, p


def adjacency(ids):
    a = np.zeros((21, 21))
    for r in csv.DictReader((HERE / "edges.csv").read_text().splitlines()):
        i, j = [ids.index(int(x)) for x in r.values()]
        a[i, j] = a[j, i] = 1
    if (
        a.sum() != 78
        or a.trace()
        or a[ids.index(9)].sum()
        or connected_components(a)[0] != 2
    ):
        raise ValueError("Graph changed")
    return a


def write(name, fields, rows):
    with (HERE / name).open("w") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(fields.split())
        for row in rows:
            w.writerow(
                [
                    round(float(x), 8) if isinstance(x, (float, np.floating)) else x
                    for x in row
                ]
            )


def fit_null(y, e):
    # Poisson fit with county and calendar fixed effects and offset.
    mu = np.broadcast_to(e, y.shape).copy()
    for _ in range(10):
        mu *= y.sum(-1, keepdims=True) / mu.sum(-1, keepdims=True)
        mu *= y.sum(-2, keepdims=True) / mu.sum(-2, keepdims=True)
    return mu


def trend(ids, n, p):
    y = n.sum(2)
    e = (p * (n.sum(0) / p.sum(0))).sum(2)
    mu = fit_null(y, e)
    # Project slope columns away from the nuisance indicators.
    i, t = np.indices(y.shape)
    nuisance = np.column_stack((np.eye(21)[i.ravel()], np.eye(16)[t.ravel(), 1:]))
    x = np.eye(21)[i.ravel()] * T[t.ravel(), None]
    sw = np.sqrt(mu.ravel())[:, None]
    res = x - nuisance @ np.linalg.lstsq(nuisance * sw, x * sw, rcond=None)[0]
    info = (res * sw).T @ (res * sw)
    assert np.linalg.matrix_rank(info) == 20
    inv = np.linalg.pinv(info, hermitian=True)

    def q(counts, fitted):
        score = ((counts - fitted) * T).sum(-1)
        return ((score @ inv) * score).sum(-1)

    stat = q(y, mu)
    rng = np.random.default_rng(198501)
    sims = np.stack(
        [rng.multinomial(int(o.sum()), m / m.sum(), 9999) for o, m in zip(y, mu)], 1
    )
    exceed = int((q(sims, fit_null(sims, e)) >= stat).sum())
    print(
        "Global score",
        stat,
        "df 20, asymptotic p",
        chi2.sf(stat, 20),
        "exceed",
        exceed,
        "p",
        (1 + exceed) / 10000,
    )
    write(
        "global_test.csv",
        "score df asymptotic_p simulations exceedances mc_p",
        [[stat, 20, chi2.sf(stat, 20), 9999, exceed, (1 + exceed) / 10000]],
    )
    rows = []
    for code, o, ref in zip(ids, y, e):

        def prob(s):
            return softmax(np.log(ref) + s * T)

        b = brentq(lambda s: prob(s) @ T - o @ T / o.sum(), -2, 2)
        se = (o.sum() * (prob(b) @ (T - prob(b) @ T) ** 2)) ** -0.5
        rows.append(
            [
                code,
                b,
                se,
                *list(100 * np.expm1([b, b - 1.96 * se, b + 1.96 * se])),
                2 * norm.sf(abs(b / se)),
            ]
        )
    ps = np.array([row[-1] for row in rows])
    order = ps.argsort()
    holm = np.maximum.accumulate(ps[order] * np.arange(21, 0, -1)).clip(0, 1)[
        order.argsort()
    ]
    write(
        "slopes.csv",
        "county log_slope se annual_pct lower95_pct upper95_pct p holm_p",
        [row + [adj] for row, adj in zip(rows, holm)],
    )


def spatial_map(e, a):
    # Proper CAR covariance, standardized to correlation, independent Gotland.
    v = np.linalg.inv(np.eye(21) + np.diag(a.sum(1)) - a)
    corr = v / np.sqrt(np.outer(v.diagonal(), v.diagonal()))
    r = 0.5 * corr + 0.5 * np.eye(21)
    # Gaussian conditioning. Observation order is county-major.
    cov = np.kron(r, 0.20**2 * np.ones((16, 16)) + 0.015**2 * np.outer(T, T))
    cov += np.kron(np.ones((21, 21)), 0.15**2 * np.eye(16))
    cov += np.diag(1 / e.ravel())
    precision = np.linalg.inv(cov)
    out = np.zeros((21, 8, 336))
    for c in range(21):
        ix = np.arange(8, 16) + 16 * c
        out[c] = -np.linalg.solve(precision[np.ix_(ix, ix)], precision[ix])
        out[c][:, ix] = 0
    return out


def synthetic(z, c):
    # Ridge on centered controls around uniform weights, exact sum-one constraint.
    donors = np.delete(z, c, axis=1)
    center = donors.mean(1, keepdims=True)
    x = donors - center
    x = x - x[:, :, :8].mean(2, keepdims=True)
    gap = z[:, c, :8] - center[:, 0, :8]
    pre = x[:, :, :8]
    b = np.linalg.solve(
        pre.transpose(0, 2, 1) @ pre + np.eye(8) * 4,
        (gap - gap.mean(1, keepdims=True))[..., None],
    )
    w = (pre @ b)[:, :, 0]
    return (
        center[:, 0, 8:]
        + gap.mean(1, keepdims=True)
        + (w[:, :, None] * x[:, :, 8:]).sum(1)
    )


def predict(z, e, g):
    rest = ((z * e).sum(1, keepdims=True) - z * e) / (e.sum(0) - e)
    pre = z[:, :, :8] - rest[:, :, :8]
    did = (
        rest[:, :, 8:]
        + pre.mean(2, keepdims=True)
        + (pre @ T[:8])[:, :, None] * T[8:] / (T[:8] @ T[:8])
    )
    sc = np.stack([synthetic(z, c) for c in range(21)], axis=1)
    bayes = 1 + ((z.reshape(len(z), -1) - 1) @ g.reshape(168, -1).T).reshape(-1, 21, 8)
    return np.maximum(np.stack([did, sc, bayes]), 0)


def select(rows):
    eligible = []
    for method in METHODS:
        group = {row[0]: row for row in rows if row[1] == method}
        hist = group["historical"]
        if (
            all(
                np.isfinite(float(v))
                for row in group.values()
                for v in row[2:]
                if v != ""
            )
            and round(hist[5] * 21) >= 19
            and max(group[tag][6] for tag in ("stable", "drift")) <= 0.075
        ):
            eligible.append((hist[4], hist[8], method))
    return min(eligible)[2] if eligible else None


def benchmark(ids, n, p):
    # Never estimate benchmark reference rates from 1978-1985 outcomes.
    e = p @ (n[:, :8].sum((0, 1)) / p[:, :8].sum((0, 1)))
    y = n.sum(2)
    g = spatial_map(e, adjacency(ids))
    weights = e[:, 8:] / e[:, 8:].sum(1, keepdims=True)

    def errors(outcomes):
        z = outcomes / e
        err = z[None, :, :, 8:] - predict(z, e, g)
        return (err * weights).sum(-1), np.mean(err**2, axis=(2, 3))

    levels = (y[:, :8].sum(1) + 10) / (e[:, :8].sum(1) + 10)

    def draw(seed, drift):
        rng = np.random.default_rng(seed)
        trend = rng.normal(0, drift, (2000, 21, 1))
        counts = rng.poisson(e * levels[:, None] * np.exp(trend * T))
        return errors(counts)

    calib, _ = draw(197801, 0)
    half = np.sort(abs(calib), axis=1)[:, 1900, :]
    scenarios = [
        ("historical", errors(y[None])),
        ("stable", draw(197802, 0)),
        ("drift", draw(197803, 0.02)),
    ]
    rows = []
    for tag, (err, mse) in scenarios:
        for j, name in enumerate(METHODS):
            flags = (np.abs(err[j]) > half[j]).mean(1)
            mcse = flags.std(ddof=1) / np.sqrt(len(flags)) if len(flags) > 1 else ""
            rows.append(
                [
                    tag,
                    name,
                    len(flags),
                    np.sqrt(mse[j].mean()),
                    np.sqrt((err[j] ** 2).mean()),
                    1 - flags.mean(),
                    flags.mean(),
                    mcse,
                    2 * half[j].mean(),
                    np.mean(flags > 0),
                ]
            )
    write(
        "benchmark.csv",
        "scenario method panels annual_rmse pooled_rmse coverage flag_fraction mcse mean_width any_flag_fraction",
        rows,
    )
    print("Selected", select(rows))
    obs = scenarios[0][1][0]
    write(
        "placebos.csv",
        "county method observed_minus_predicted lower95_gap upper95_gap flagged",
        [
            [
                code,
                name,
                obs[j, 0, i],
                obs[j, 0, i] - half[j, i],
                obs[j, 0, i] + half[j, i],
                int(abs(obs[j, 0, i]) > half[j, i]),
            ]
            for i, code in enumerate(ids)
            for j, name in enumerate(METHODS)
        ],
    )


if __name__ == "__main__":
    inputs = data()
    trend(*inputs)
    benchmark(*inputs)
