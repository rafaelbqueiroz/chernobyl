# Evidence register

Last reviewed 27 December 2026. This selective inventory records what each source can support. Source listings do not establish data access, independent validation or permission to redistribute.

## C01 · Conditional power under hypothetical assumptions

**Status:** calculated and reproduced locally. **Scope:** the two-group design in [section 2](PROTOCOL.md).

For 100,000 combined events and RR = 1.01, the rejection probability is 0.348284962. The complement is 0.651715038. All five rows of the [README](README.md) use the RR = 1.01 rows in [power.csv](power.csv). Convert rejection probabilities to percentages and subtract one from minimum_rr_80pct before converting to percentages. Values rounding to 100% are displayed as >99.99%.

**Trace:** [inputs and algorithm](power.py) → [tests](test_power.py) → [run record](RESEARCH_LOG.md). The calculation makes no claim about actual power in any country or the magnitude of any historical effect.

## External sources

| ID | Source | Supported use | Limitation |
|---|---|---|---|
| E01 | Copernicus ERA5 [single levels](https://cds.climate.copernicus.eu/datasets/reanalysis-era5-single-levels) and [pressure levels](https://cds.climate.copernicus.eu/datasets/reanalysis-era5-pressure-levels) | Historical meteorological reanalysis | Does not measure radioactive contamination |
| E02 | [Evangeliou et al., 2016](https://pubmed.ncbi.nlm.nih.gov/27376994/) | European air and deposition compilation | Verify original records, interpolation and station overlap |
| E03 | [IARC CI5plus](https://ci5.iarc.who.int/CI5plus/) | Annual incidence in selected populations, through 2017 at most in the consulted edition | Start years, coverage and denominators require registry checks |
| E04 | [WHO Mortality Database](https://platform.who.int/mortality) | Deaths by cause, age, sex, year and territory | Boundaries and completeness may differ from incidence registries |
| E05 | [Brenner et al., 2011](https://pubmed.ncbi.nlm.nih.gov/21406336/) | Ukrainian study with individual dose estimation and repeated thyroid screening | Does not identify a worldwide effect |
| E06 | [Cardis et al., 2006](https://pubmed.ncbi.nlm.nih.gov/16628547/) and [IARC briefing](https://www.iarc.who.int/wp-content/uploads/2018/07/IARCBriefingChernobyl.pdf) | Model-based European cancer projections through 2065 | Projections cannot be counted as confirmed cases or deaths |

## Methods selected for later stages

- [PRISMA-ScR](https://www.prisma-statement.org/scoping) for reporting a future scoping review.
- [STROBE](https://www.strobe-statement.org/) and [RECORD](https://journals.plos.org/plosmedicine/article?id=10.1371/journal.pmed.1001885) for applicable observational and routinely collected data reporting items. Document which items apply to an ecological design.
- [Morris, White and Crowther, 2019](https://doi.org/10.1002/sim.8086) for designing future simulations using ADEMP.

These are planned uses. No completed checklist, formal registration or independent review is claimed.

## Pilot evidence map

[SR-20261227-01](review/README.md) links each observation to a publication through stable record IDs. R02, R20 and R25 overlap E05, E06 and E02 respectively. Count each publication once.

## Expanded retrieval

[SR-20261227-02](review/SR-20261227-02/README.md) separates [selected Chernobyl evidence](review/SR-20261227-02/EVIDENCE.md) from [outside methods](review/SR-20261227-02/METHODS.md). Study-level independence has not been established.

## C02 · Availability only

[F01](feasibility/README.md) and the [registry table](feasibility/coverage.csv) document the first aggregate data checks. Completeness is conditional on the stated age, sex and calendar requirements. No association estimate was produced.

## C03 · SE01 exploratory baseline

[Source and methods](sweden/README.md) · [County estimates](sweden/counties.csv) · [Conditional tests](sweden/tests.csv). Unequal recorded incidence in 1970–1985 is not evidence about accident effects. The SSM and SGU inventory is separate.

## C04 · SE02 trend heterogeneity and placebo selection

[Global test](sweden/se02/global_test.csv) · [Slopes](sweden/se02/slopes.csv) · [Benchmark](sweden/se02/benchmark.csv). Relative trends varied before 1986. Only trend DiD met both simulation limits and the historical coverage threshold. The Bayesian model minimized historical error. [Assumptions and interpretation](sweden/se02/README.md).

## C05 · Environmental availability

[Source audit](sweden/se02/environment/README.md). Two published county series agree to rounding. Municipal parent codes require reconciliation before any linkage. No health inference follows.

## C06 · SE03 conditional power

[Pre-fit plan](sweden/se03/PLAN.md) · [Seven alternatives and MDEs](sweden/se03/power.csv) · [Simulation precision](sweden/se03/precision.csv) · [Null errors](sweden/se03/null.csv). None of the three specifications passed all scenarios. This is a design-specific simulation result. No Swedish post-1985 incidence or attributable risk was estimated.

## C07 · Heby and proxy interpretation

[Reconstruction](sweden/se03/GEOGRAPHY.md) · [Aligned county bounds](sweden/se03/aligned.csv) · [Protocol §9](PROTOCOL.md). The 1985 population allocation reconciles all 21 county totals. The derivation cannot establish the original authors' weighting or absorbed thyroid dose.
