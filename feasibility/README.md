# F01 · Swedish feasibility audit | 27 December 2026

**Decision: continue registry validation. Defer exposure linkage.** We retrieved actual annual population statistics and hourly reanalysis. These data do not identify individual radiation exposure. No association was fitted or tested.

## What worked

| Source | Tested unit | Result |
|---|---|---|
| [Socialstyrelsen Cancer Statistics](https://sdb.socialstyrelsen.se/if_can/val.aspx) | Gävleborg County (21), thyroid (194), both sexes combined, all tumor types, international incidence definition | 1976–2017 inclusive. Both counts and rates per 100,000 returned 42 years × 18 age bands = 756 numeric cells each, excluding totals. Annual count totals matched band sums |
| [IARC CI5plus](https://ci5.iarc.who.int/ci5plus/download/) | Summary release 2024 1.1, thyroid C73, sex and age. Also checked detailed registry dictionary | Both archives had the same 124 identifiers. Neither listed Sweden or Finland. The website's advertised population count and the file dictionary count differ. The audit uses the downloaded files |
| [ERA5 via Open-Meteo](https://open-meteo.com/en/docs/historical-weather-api) | Request near Gävle at 60.67 N, 17.14 E. Returned 60.75 N, 17.25 E | 1,584 consecutive UTC hours from 26 April through 30 June 1986. Precipitation, 10 m wind speed and direction were numeric throughout. One grid cell is not a county mean or a plume reconstruction |

The Swedish portal offers 1970–2025. Only 1976–2017 was tested. Its thyroid note flags changing numbers of tumors reported per person since 2012, with smaller effects under the international definition used here. Registration at diagnosis does not prove residence in 1986. Age at diagnosis is not age at exposure. Verify coding equivalence to C73 and changes in county boundaries. The pilot did not retrieve Swedish person-time separately or split by sex. Do not infer denominators from rounded rates.

## How to read the [coverage table](coverage.csv)

We required numeric nonnegative case counts and positive person-time for each of 18 known-age categories in each of two sex codes. Unknown age (19) was set aside, not counted as zero. The baseline is 1976–1985 and follow-up 1991–2017, excluding the transition interval. First and last complete years alone do not imply continuous coverage.

Fourteen of 124 identifiers passed both windows. Six were European entries (Denmark, Saarland, Iceland, Norway, Geneva and England). Eight were overlapping Los Angeles entries. **These are not 14 independent cohorts.** Belarus covered only three baseline years under this rule. The screen is intentionally strict and does not certify coding, ascertainment or exposure quality. Annual geographic comparisons cannot establish individual causal effects.

## Unresolved radiation data

- [Evangeliou et al.](https://doi.org/10.1016/j.envpol.2016.05.030) distinguish original observations available by request from an interpolated product. The [historical grid link](https://radio.nilu.no/Chernobyl/Griddeddata.aspx) returned HTTP 404 and [NILU](https://radio.nilu.no/) listed the service as expired. No data request was sent.
- The [JRC REM portal](https://remon.jrc.ec.europa.eu/About/Environmental-Monitoring/REMdb) redirected to a temporary service unavailability notice. No Swedish 1986 measurement series was verified. An access failure is not evidence of missing observations.
- Do not assign a weather cell or caesium deposition to individuals as thyroid dose. Check independent station provenance, date, nuclide, sampling medium, interpolation and residence history before linkage. If only area-level exposure is defensible, report that limitation.

## Reproduce privately

Use Python 3.12 without optimization. Copy [audit.py](audit.py) to an empty private directory and run `python audit.py --fetch`. The command requests public data including two read-only Swedish table queries and writes local working copies. Re-run `python audit.py` offline with these files. Never commit raw responses. Provider revisions, access and forms can change. The Swedish and weather outputs record structural checks only.

| Reference file | SHA-256 |
|---|---|
| summary.zip | 426143e944fd3efc6b5998a206457c57f4bf6747168eca1fbe9ec061cb1e19a5 |
| detailed.zip | caa5731b6616317f562ab717ccfa5c379acd989f12ac9bf901d5dc03a7edcb38 |
| coverage.csv | 877bdecf769798bbf2f50c37b44a98a46215c09fe31fff25864029658ea5c0a9 |

Credit: International Agency for Research on Cancer, Cancer Incidence in Five Continents Plus, October 2024 download, accessed 27 December 2026. Observe IARC noncommercial terms. Swedish statistics are from Socialstyrelsen. Weather data are from Open-Meteo using ERA5 reanalysis. The repository distributes availability indicators only.

## Next decision

Obtain a verified Swedish historical radiation series or a documented dose reconstruction and assess independent validation. Check matched population denominators, migration, screening and age-at-exposure resolution. Until then the output is a data availability audit, not a cancer trend analysis.

## SE01 clarification · 27 December 2026

The Open-Meteo ERA5 request tested surface precipitation and 10 m wind only. The [historical API](https://open-meteo.com/en/docs/historical-weather-api) also lists 100 m wind, which this check did not retrieve. These fields are insufficient for three-dimensional atmospheric transport. The full [Copernicus CDS ERA5 pressure-level product](https://cds.climate.copernicus.eu/datasets/reanalysis-era5-pressure-levels) provides 37 pressure levels. Do not confuse it with the [13-level time-series subset](https://cds.climate.copernicus.eu/datasets/reanalysis-era5-pressure-levels-timeseries). Any future FLEXPART or HYSPLIT assessment would require separate verification of model-specific meteorological inputs, including vertical and surface fields. No three-dimensional simulation was performed.

See [SE01](../sweden/README.md) for the baseline-only analysis and the [separate Swedish environmental inventory](../sweden/ENVIRONMENT.md). F01's later outcome tables were excluded.
