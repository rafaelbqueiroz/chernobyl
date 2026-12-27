# SE01 · Thyroid cancer incidence in Sweden, 1970–1985

**Unreleased · Exploratory analysis · 27 December 2026**

Recorded incidence differed across Sweden's 21 counties before the accident. The county ordering was less stable than the overall result. The data do not establish why counties differed. No exposure measure or post-1985 cancer outcome entered this analysis.

[Boundary audit and analysis plan](PLAN.md) · [Aggregate data](baseline.csv) · [Results by county](counties.csv) · [Tests](tests.csv) · [Separate environmental inventory](ENVIRONMENT.md)

## Data and audit

The input has 12,096 cells (21 counties × 16 years × 2 sex codes × 18 age bands). Of these, 8,818 (72.9%) were zero and 2,166 contained one case. We pooled 5,324 recorded cases over approximately 131.77 million person-years. The national table had two additional cases without a matching county count. Their reason is unknown. County totals alone define the internal reference.

The [plan commit](https://github.com/rafaelbqueiroz/chernobyl/commit/8007134db7af6824819f6be0287b8a79a68c97a3) followed the boundary audit and preceded heterogeneity calculations. It records prior access in F01. Computation was restricted to the baseline. A 1969 population stock initializes the first annual denominator. Only administrative metadata were used to investigate later mergers. No direct 1997/98 discontinuity test was run.

## Did rates vary beyond expected counting noise?

Under equal incidence within each year × age × sex stratum, each case is allocated to counties in proportion to person-time. The expected count is the sum of these allocations in expectation. The standardized incidence ratio (SIR) divides observed by expected. The conditional Monte Carlo test preserves every stratum total. This accounts for zeros and dependence induced by using the same counties as the reference.

| Window | Counties | Cases | Pearson statistic | At least as extreme / 19,999 | Monte Carlo p |
|---|---:|---:|---:|---:|---:|
| 1970–1985, primary | 21 | 5,324 | 120.75 | 0 | 0.00005 |
| 1970–1977 | 21 | 2,493 | 35.14 | 390 | 0.01955 |
| 1978–1985 | 21 | 2,831 | 126.39 | 0 | 0.00005 |
| Full window excluding five boundary-check counties | 16 | 3,159 | 99.31 | 0 | 0.00005 |

The plus-one estimate is (exceedances + 1) / 20,000. The minimum reported value is the simulation resolution, not an exact tail probability. Primary inference concerns equal rates across counties under this model, not a geographic clustering mechanism. The half-period SIR rank correlation was 0.374. Stockholm moved from 1.013 to 0.808, for example. A single time-invariant geographic adjustment could miss changing registration or incidence patterns. The secondary tests are sensitivity checks.

![Standardized incidence ratios and pointwise intervals for all 21 counties](forest.svg)

Pointwise 95% Poisson intervals hold expected counts fixed. The CSV also reports an exploratory family-wise diagnostic comparing each absolute Pearson residual with the simulated maximum across counties. Östergötland, Skåne, Gävleborg and Stockholm had adjusted values below 0.05. Stockholm was close to that threshold (0.04615). Avoid interpreting these as persistent risk categories. Indirect standardization uses different county weights. Ratios are relative to the internal reference, not pairwise causal contrasts.

## Smoothing and sensitivity

We used an exploratory **nonspatial** Poisson–Gamma model. If O is the count, E the expected count and θ the relative rate, O follows Poisson(Eθ). A Gamma(k,k) prior in shape-rate form yields a Gamma(k+O,k+E) posterior. Marginal likelihood gave k = 54.92. Gotland moved from SIR 0.739 to a posterior mean of 0.898 (95% conditional credible interval 0.713–1.104). Östergötland moved from 1.457 to 1.375 (1.247–1.509). These intervals omit uncertainty in k and the estimated reference. The global test uses unsmoothed data.

This approach borrows information across counties without assuming that neighbors are more alike. BYM2 would additionally need an audited adjacency graph compatible with recoded boundaries, explicit handling of Gotland as an island, scaling and prior sensitivity. A map of exposure cannot define that graph. A BYM2 fit was deferred. There is no claim of spatial autocorrelation.

Counts refer to recorded diagnoses. Differences in detection, referral, coding, migration, ascertainment and other determinants can remain. The conditional model does not allow extra dependence from shared clinical practices. These are all-age comparisons, not individual exposure histories or a cohort defined by age in 1986.

## Reproduce

Run in this directory with Python 3.12.16, NumPy 2.3.5 and SciPy 1.17.0. The snapshot needs no network.

```sh
python -m pip install -r requirements.txt
python -m unittest -v
python analysis.py baseline.csv /tmp/se01-output
cmp counties.csv /tmp/se01-output/counties.csv
cmp tests.csv /tmp/se01-output/tests.csv
python figure.py
```

To audit fresh source tables run `python baseline.py /tmp/se01-input --fetch` and compare the resulting baseline.csv with this snapshot. Source availability and revisions may vary. The offline analysis checks SHA-256 8722180285f119d955511d1f7896b6ca6660cd8a128937a58318837e1b90a1c6. Preserve line endings. Use a separate run ID for a revised extract.

### Provenance and fields

- [Socialstyrelsen](https://sdb.socialstyrelsen.se/if_can/val.aspx), Swedish Cancer Register statistics, international incidence definition, diagnosis 194, all morphologies, county and sex, annual counts and crude rates. [Database terms](https://www.socialstyrelsen.se/statistik-och-data/oppna-data/statistikdatabaser/) list CC0.
- [Statistics Sweden](https://www.statistikdatabasen.scb.se/pxweb/en/ssd/START__BE__BE0101__BE0101A/BefolkningNy/), TAB638, BE0101N1, annual population stocks, [open data terms](https://www.scb.se/vara-tjanster/oppna-data). Both sources accessed 27 December 2026. No individual records.
- baseline.csv stores county as a two-digit code, diagnosis year, registry sex, five-year age bands through 80–84 and 85+, count and estimated person-years. Count data are public aggregates. Denominators are adjacent year-end averages after harmonization. The code checks crude rates within half a displayed rounding unit. Missing or invalid cells fail validation.
- counties.csv contains observed and expected totals, SIR, pointwise limits, the maximum-residual adjusted p-value, empirical Bayes estimates with conditional limits and half-window SIRs. County codes in this output are integers. Join after converting both keys to integers.
