# SE02 · Historical baseline validation plan

27 December 2026 · Unreleased · Written before SE02 outcome fits. SE01 half-period summaries were known. This is internal validation, not full investigator blinding or formal registration.

Verify the SE01 hash. Use 1970–1985 only. Never pass deposition or later outcomes to statistical code. No real treatment labels. Test heterogeneity of county log-linear trends relative to expected counts standardized by age, sex and year. Use a conditional Poisson score test with county and year adjustment, simulate under the common-trend null, and report county slopes, intervals and multiplicity adjustments. Heterogeneity is not a group-specific test of parallel trends.

## Placebo

Each county is pseudo-treated in turn. Fit on 1970–1977, hide its 1978–1985 outcomes, allow contemporaneous outcomes in the 20 remaining counties. Standardize with pooled 1970–1977 age-sex rates. Target the eight-year case gap divided by expected cases. Report annual and eight-year RMSE with equal county weights.

1. DiD extrapolating the county-specific linear difference from the rest of Sweden.
2. Ridge synthetic control with sum-one donor weights, possible negative weights and intercept correction.
3. Bayesian Gaussian space-time model with county intercepts and slopes, shared years and variance scaled to expected counts. Compare two GISCO adjacency graphs. Keep Gotland spatially isolated.

Calibrate common two-sided 95% prediction interval procedures on 2,000 plug-in Poisson null panels with training-period levels. Evaluate 2,000 fresh stable null and 2,000 heterogeneous drift panels without treatment. Report pointwise false positives, coverage, interval widths and errors. Historical flags are dependent and may represent other shocks.

## Decision

Select the lowest observed aggregate RMSE among methods covering at least 19/21 historical targets with simulated pointwise false positives no higher than 7.5% in both scenarios and no numerical failures. Break ties by narrower intervals. If none qualifies retain a provisional predictor only. Actual causal use requires exposure contrasts and valid donors established separately before any post-1985 outcome access.
