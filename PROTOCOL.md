# Research protocol and statistical analysis plan

**Working draft · See VERSIONING.md for citation policy**  
[Evidence register](EVIDENCE.md) · [Decision history](RESEARCH_LOG.md)

## 1. Questions and status

| Question | Unit and target | Status |
|---|---|---|
| What difference can an idealized comparison detect? | Minimum rate ratio above one at 80% conditional power | Completed before formal registration |
| Do environmental and health records overlap? | Registry catchment, year, age and sex, with documented denominators | Proposed feasibility assessment |
| Do regional rates vary with reconstructed thyroid dose? | Area-level incidence rate ratio per 0.1 Gy difference in estimated mean thyroid dose | Conditional on feasibility and a frozen analysis plan |
| Can published projections be evaluated? | Comparable excess estimates over matched populations and time horizons | Comparability review proposed |

The environmental inventory may cover multiple continents. Begin with Europe because a regional compilation is documented in E02. Report coverage explicitly. No worldwide extrapolation, individual attribution or causal estimate is planned under this protocol.

## 2. Completed conditional power analysis

Assume independent Poisson counts for two groups with equal person-time. Given their combined count n, the second count X follows a binomial distribution with probability p = RR / (1 + RR), where RR is the second rate divided by the first. The null hypothesis is RR = 1.

Choose the largest integer k with P(X ≤ k | p = 0.5) ≤ 0.025. Reject for X ≤ k or X ≥ n − k. If k = −1, rejection is impossible. The sum of the two tail probabilities under a specified alternative gives conditional power. The actual null rejection probability can be below 0.05. Solve numerically for RR > 1 at 80% power. Report 100 × (RR − 1) as a percentage increase.

The grid crosses five totals from 1,000 to 10,000,000 with six rate ratios (1, 1.0001, 1.001, 1.01, 1.05, 1.10). These choices illustrate sensitivity to sample size. A population attributable fraction cannot be substituted for a between-group rate ratio.

### CSV dictionary

| Column | Definition |
|---|---|
| synthetic_total_events | Fixed total across both groups for one outcome |
| rate_ratio | Assumed second-to-first rate ratio |
| rejection_probability | Conditional power, or type I error at RR = 1 |
| minimum_rr_80pct | Numerically estimated rate ratio at 80% power for this total |
| lower_inclusive, upper_inclusive | Rejection boundaries for the second count |

## 3. Documentation before empirical analysis

Record eligibility decisions from metadata before inspecting exposure–outcome contrasts. Document prior access to data and published findings. Freeze the search strategy, jurisdiction list, age bands, outcome definitions, exposure sources, covariates, exclusions, sensitivity analyses and code version in a timestamped public registration before confirmatory work. Add its persistent identifier here. Log later deviations with dates, reasons and knowledge of results. Classify unplanned analyses as exploratory.

For a scoping review, define databases, complete search strings, dates, language limits, deduplication, screening, exclusion reasons and extraction fields. Report the selection flow using PRISMA-ScR. The [pilot](review/README.md) is a capped discovery sample. The [expanded search](review/SR-20261227-02/README.md) adds multilingual retrieval and a separate comparator stream. Independent eligibility assessment remains pending.

## 4. Environmental evidence

Use E01 for meteorological context from 26 April through 30 June 1986. Inventory historical monitoring separately using E02. Distinguish air concentration (Bq/m³), deposition (Bq/m²) and absorbed thyroid dose (Gy). Record isotope, sample window, decay reference date, uncertainty, detection limit and duplicates across compilations. Do not use caesium-137 deposition as a substitute for iodine-131 thyroid dose.

Assess published maps against independent stations in spatial blocks. Report coverage, median absolute errors and signed bias by country and sample medium. If a station contributed to the map, label its comparison internal. Where independence cannot be established, report descriptive coverage only. Weather alone cannot identify individual uptake.

## 5. Proposed registry study

**Eligibility.** Require harmonizable boundaries, age- and sex-specific counts and person-time, coding history and information on screening. Assess completeness and migration. Retain missing and suppressed cells as distinct unknowns. Do not treat them as zero. Record each inclusion and exclusion. Review data terms, privacy and ethics requirements before access.

**Population.** Prioritize residents younger than 18 on 26 April 1986. If only birth year is known, use 1969–1985 as a conservative subset and exclude ambiguous years. Do not infer individual histories from broad age bands. If only residence at diagnosis is available, restrict interpretation to the registration area.

**Outcomes and periods.** Primary outcome is incident thyroid cancer. Analyze thyroid cancer mortality separately as secondary. Defer other cancers. Assess 1976–1985 for age-specific historical trends, 1986–1990 as a transition period and 1991 through the last common year for follow-up. Earlier age-specific rates describe different cohorts. Verify coverage using E03 and E04. Do not assume complete follow-up through 2026.

**Model.** If defensible mean thyroid doses exist, fit a Poisson rate model to annual counts with a log person-time offset, adjusting for age, sex, calendar year, country and screening intensity. Assess within-country exposure variation, covariate overlap, overdispersion, region-level clustering and spatial dependence. Avoid fitting time-invariant regional exposure alongside region fixed effects. Specify the uncertainty estimator and minimum usable cluster count before fitting. Report absolute rate differences and rate ratios with 95% intervals.

**Detection bias.** Compare strata with similar screening and periods with stable examination protocols. Examine tumor size or stage if available. Assess coding, diagnostic access and dietary iodine. Explore cohorts born from 1988 onward as a comparison for acute exposure, acknowledging age and period differences. E05 illustrates individual dosimetry under repeated screening. Aggregate registry data cannot reproduce that design.

**Stopping rules.** If denominators are absent, dose contrasts lack support, or screening and dose cannot be separated, stop the corresponding inferential analysis and report the limitation. A regional association alone cannot establish individual risk. Do not interpret a nonsignificant result as evidence of zero effect.

## 6. Design-specific power and projections

Before fitting the primary contrast, plan simulations using ADEMP. Define aims, data-generating mechanisms, estimands, methods and performance measures. Include unequal denominators, overdispersion, regional dependence, exposure error and changes in detection. Justify parameter ranges from external evidence, freeze the grid and record seeds and software. Use at least 5,000 replicates per scenario. Report Monte Carlo uncertainty, false positive rates, power, interval coverage and failed fits. Do not calculate retrospective power from the observed effect.

For E06, separate estimates through 2005 from later projections. Match populations, counterfactuals, time horizons and uncertainties. Require a reproducible prediction for the selected endpoint and an independent estimate of excess risk. Do not interpolate linearly to 2065, compare predicted excess with total observed counts or add overlapping populations. If the counterfactual is unsupported, publish a comparability assessment only.

## 7. SE01 exploratory amendment

The [county baseline](sweden/README.md) uses 1970–1985 at the project owner’s request, extending the historical window in section 5 for this pilot only. It is a descriptive all-age analysis with no exposure linkage. The [time restriction and audit](sweden/PLAN.md) apply only to SE01. Priority A screening is paused.

## 8. SE02 historical design decision · 2026-12-27

D17–D19. The [plan](sweden/se02/PLAN.md) and [results](sweden/se02/README.md) select county-specific linear trend DiD as the primary candidate for an eight-year comparative analysis. Freeze the training-only age-sex standard, additive ratio gap against expected-count-weighted donors and extrapolation of the pre-period difference. Retain the specified Bayesian predictor for sensitivity and ridge synthetic control as a comparator. No substitution based on later results.

Keep diagnoses after 1985 closed. Before access, resolve geographic discrepancies, specify the estimand, exposure contrast, donor eligibility and spillover assumptions, latency, time windows, multiplicity and uncertainty plan. Revalidate the actual donor design and assess power using pre-1986 and simulated inputs only. The placebo used all remaining counties as peers and does not establish untreated controls. If identification or calibration fails, stop causal estimation and record a dated amendment. No exposure linkage or formal preregistration has occurred.

## 9. SE03 · Swedish comparison and decision before SE04

**27 December 2026 · Unreleased · Hold formal freeze and later outcomes.** This section governs the Swedish simulation and supersedes section 8 for the proposed longer horizon only. Section 5 remains a separate dose-based question. The [dated design](sweden/se03/PLAN.md) and [validation](sweden/se03/README.md) document a failed feasibility gate. No confirmatory analysis is authorized by this draft.

### Population, estimand and groups

All-age residents by county at diagnosis, both registry sexes and 18 age bands. Primary endpoint is incident thyroid cancer, Socialstyrelsen diagnosis 194 under the international incidence definition, all morphologies. Use only county-assigned events and aligned person-time. Pool 1970–1985 national stratum rates for indirect standardization. The design targets the sum of observed minus counterfactual cases across high counties per summed expected case within each window. Simulated increases are relative to active counterfactual rates. The observed gap would describe a geographic contrast. It cannot identify an individual effect or an excess due to Chernobyl.

Use [2022 county averages](sweden/se02/environment/check_2022.csv) in kBq/m². The design cutoffs do not imply safety boundaries.

- High, at least 10 after exclusions — Gävleborg (21), Västernorrland (22), Västerbotten (24).
- Lower deposition, below 3 — Stockholm (01), Östergötland (05), Jönköping (06), Kronoberg (07), Kalmar (08), Blekinge (10), Skåne (12), Halland (13), Västra Götaland (14), Värmland (17), Örebro (18), Dalarna (20), Norrbotten (25).
- Intermediate, excluded — Södermanland (04), Gotland (09), Jämtland (23). Separately exclude Uppsala (03) and Västmanland (19) under the pre-fit rule. [Heby](sweden/se03/GEOGRAPHY.md) is resolved for a new population-weighted series only.

### Exposure interpretation and secondary outcomes

Cs-137 has a physical half-life of about 30 years. I-131 decays by half in about eight days. Thyroid uptake depends on timing, age and ingestion, including milk. [R26](https://doi.org/10.1038/332245a0) found different rainfall relationships for caesium deposition and iodine in grass and milk in the UK. It supplies no Swedish conversion factor. See [NCI](https://www.cancer.gov/about-cancer/causes-prevention/risk/radiation/i-131), [EPA](https://www.epa.gov/radiation/radionuclides) and [UNSCEAR](https://www.unscear.org/unscear/uploads/documents/unscear-reports/UNSCEAR_2008_Report_Vol.II.pdf).

County Cs-137 is an imperfect ecological proxy for fallout. Never substitute it for I-131 thyroid dose. Classical independent error may attenuate an association under restrictive models. Geographic aggregation, categorization, diet, migration, screening and correlated errors can bias either way. Lower counties also received fallout. Food distribution across boundaries and shared clinical changes can contaminate comparisons. No unaffected donors or continued parallel residual trends have been established.

**No secondary endpoint for this Swedish comparison.** Keep mortality in the separate broader question. Chronic external and ingested Cs-137 exposure motivates considering non-thyroid solid cancers in an independent future protocol. A composite combines organ doses, latencies, ascertainment and risk factors. Leukemia requires a separate marrow-dose model, subtype definitions and induction windows. Do not pool either endpoint to gain power. Require a pre-1986 registry coding audit, dose rationale, separate power analysis and multiplicity plan before adding any endpoint. No secondary registry series was opened.

### Windows, uncertainty and decision

Use 1986–1995, 1996–2005 and 2006–2017 as a single three-window family. The middle window with a five-year lag is the planning target. Include 1986 as a full calendar year in the immediate-onset stress only for simulation of excess. Model permanent onset from 1986, 1991 or 1996 with no anticipation. These are scenarios, without an assertion of a biological latency. The first window includes inactive years in delayed scenarios. Never search lags for significance.

Keep county-trend DiD primary, Gaussian space-time and ridge synthetic control as sensitivity methods only. Use the [specified calibration](sweden/se03/README.md) and symmetric gap intervals with nominal two-sided family alpha 0.05 split equally across windows. Estimate power for rejection in the positive direction only. Do not infer absence of an effect from a null result. Do not interpret a geographic difference as causal without validated exposure, exchangeability, migration, ascertainment, donor spillover and follow-up checks.

**Stop decision.** The group placebo passed. DiD breached the 7.5% any-window ceiling under sustained random drift and return toward the county level. All methods breached it in at least one scenario. DiD missed the 80% power requirement for a 10% sustained increase even in the stable middle window. Preserve the negative result. No replacement model, change of outcome or relaxed threshold. A new design requires a dated, independently reviewed amendment, validation on simulated and historical inputs, and prospective public registration before outcome access. Keep SE04 closed. No protocol tag issued.
