# SE02 · Historical baseline validation

27 December 2026 · Unreleased · [Plan before fits](PLAN.md) · [Method selection](../../PROTOCOL.md) · [Separate environmental audit](environment/README.md)

**County-trend DiD was the only eligible method.** The Bayesian predictor had the lowest historical error. DiD bought protection against sustained drift with substantially wider intervals. Neither result establishes a causal effect or identifies an untreated comparison group.

## Do relative trends differ?

The [SE01 input](../baseline.csv) contains 21 counties, 16 years, two sexes and 18 age bands. The analysis checks its hash and restricts diagnoses to 1970–1985. Prior SE01 rankings and earlier project feasibility checks were known. No post-1985 diagnosis series, environmental measurements or exposure labels entered SE02 fits.

For each county-year, sum stratum person-years times national age-sex rates for that year to obtain expected counts E. The null Poisson mean is E times county and calendar-year factors. The score test adds county-specific linear time interactions after projecting out those factors. The common slope is absorbed by year effects. Conditional on county totals, simulate multinomial years from the fitted null, refit the factors and reuse the observed null information matrix. With seed 198501, 2 of 9,999 simulations met or exceeded 54.397 (20 df), giving **p = 0.0003** with the plus-one correction. [Global test](global_test.csv).

[County estimates](slopes.csv) use separate Poisson log-linear fits with log E offsets, conditioning on each county total. Annual relative change is 100 times exp(slope) minus 100. Wald intervals are pointwise. Two slopes survive Holm correction across 21 tests.

| County | Relative change per year | 95% interval | Holm p |
|---|---:|---:|---:|
| Stockholm | −2.98% | −4.40 to −1.53% | 0.00127 |
| Östergötland | +4.02% | +1.66 to +6.45% | 0.01575 |

These are changes relative to the national reference. The global result challenges a common relative trajectory across all counties. It cannot establish failed parallel trends for a specific future contrast. The SE01 rank correlation alone could not test slopes. These calculations treat reconstructed denominators and internal reference rates as fixed and assume Poisson variation. Overdispersion and shared reference uncertainty may affect inference.

## Placebo starting in 1978

Train on 1970–1977. In each of 21 rotations, hide one county's 1978–1985 outcomes. Allow contemporaneous data from the other 20 counties. These are counterfactual predictions conditional on peers. For this exercise alone freeze national age-sex rates at pooled training values and apply them to each year's population. Model observed/expected ratios. Restrict predictions to nonnegative values.

| Method | Annual RMSE | Eight-year RMSE | Covered | Historical flags | Mean 95% width | Stable FPR | Drift FPR |
|---|---:|---:|---:|---:|---:|---:|---:|
| Trend DiD | 0.554 | 0.406 | 19/21 | 2 | 1.619 | 5.24% | 4.98% |
| Ridge synthetic control | 0.425 | 0.216 | 18/21 | 3 | 0.644 | 5.28% | 18.68% |
| Bayesian space-time | 0.400 | 0.190 | 20/21 | 1 | 0.571 | 5.16% | 17.49% |

[All scenarios and Monte Carlo errors](benchmark.csv) · [County gaps and intervals](placebos.csv) · [Implementation](model.py)

Annual RMSE weights county-years equally. Eight-year RMSE weights counties equally after dividing summed observed minus predicted counts by summed expected counts. Widths use the same ratio scale. Historical flags are intervals excluding zero. Real shocks are possible, so only simulated no-intervention panels estimate false-positive rates (FPR).

- **Trend DiD** fits an intercept and linear slope to the pre-period difference from the expected-count-weighted rest of Sweden, then adds that extrapolated difference to the contemporaneous rest. This is a separate comparative trend fit per target.
- **Synthetic control** uses an intercept and sum-one donor weights with ridge penalty 4 on departures from uniform weights. Negative weights are allowed. This is a regularized variant.
- **Bayesian space-time** uses exact Gaussian conditioning for a working ratio model centered at one. Independent intercept and slope fields have SDs 0.20 and 0.015 with time centered at 1973.5. Each spatial correlation is a half mixture of identity and the correlation from inverse (identity + graph Laplacian). Shared independent year shocks have SD 0.15. Independent measurement variance is 1/E. This approximation can be poor for rare counts. Hyperparameters are fixed. The intervals below use common simulation calibration across methods.

## Calibration and decision

Use plug-in county levels (training counts + 10)/(training expected + 10). Simulate independent Poisson counts with means E times level times exp(b × centered year), without intervention. Set b to zero for calibration and stable evaluation. For drift draw independent county slopes from a centered normal distribution with SD 0.02 per year. The plan fixed the comparison and thresholds before fitting. Hyperparameters, drift magnitude and seeds are implementation choices outside that written lock.

Use 2,000 calibration panels (seed 197801). For each county and method, use the 1,901st sorted absolute eight-year error as a symmetric half-width. Center gap intervals on observed minus predicted. Use fresh sets of 2,000 panels for stable and drift evaluation (197802 and 197803). Monte Carlo SEs use between-panel variation of within-panel flag fractions conditional on calibration. No guarantee of coverage under other processes.

The [locked rule](https://github.com/rafaelbqueiroz/chernobyl/commit/6edecba14c9a8ce7bd03a3dd359ee93869a84849) requires at least 19 covered historical counties, no numerical failures and at most 7.5% pointwise FPR under both nulls. Rank eligible methods by eight-year RMSE then interval width. DiD qualified at the historical threshold. Its width was 2.83 times the Bayesian width. Sustained log-linear drift favors methods that extrapolate trends. The exercise does not assess power, nonlinear breaks or longer horizons. There is one historical split and the rotations share donors. In stable simulations DiD flagged at least one county in 66.3% of panels. Never interpret these pointwise intervals as simultaneous evidence across Sweden.

## Reproduction

From this directory, use the archived graph for offline analysis after dependency installation.

```sh
python -m pip install -r ../requirements.txt
export OPENBLAS_NUM_THREADS=1
python model.py
python -m unittest
```

[Graph construction](graph.py) matches all 21 SE01 names and codes to valid Swedish GISCO 2021 NUTS 3 polygons at 1:1 million and 1:3 million. Positive-length shared boundaries give the same [39 edges](edges.csv) in both layers. The mainland forms one component. Gotland (09) has independent spatial effects and shares calendar shocks. These are two generalizations of the same administrative source, a modern proxy for the harmonized counties. No sea link was added. © EuroGeographics for the administrative boundaries. Observe [GISCO reuse conditions](https://ec.europa.eu/eurostat/web/gisco/geodata/statistical-units/territorial-units-statistics), including non-commercial use.

```sh
python -m pip install shapely==2.2.0
d=$(mktemp -d)
for r in 01 03; do
  curl -fsSL "https://gisco-services.ec.europa.eu/distribution/v2/nuts/geojson/NUTS_RG_${r}M_2021_4326_LEVL_3.geojson" -o "$d/$r.json"
done
python graph.py "$d"
```

SHA-256 on 27 December 2026

- 01 · 554336d416056abcd1d6f3239e3d5893560ca180056971557403c6fd8ff66d2c
- 03 · 5a5a6cc672c3bc50b51a8d6b9605760dd26322f894624042872fdb9702a50ea4
