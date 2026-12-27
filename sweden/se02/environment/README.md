# SE02 · Swedish Cs-137 source audit

27 December 2026 · Unreleased · Environmental data only. No outcome linkage or exposure grouping.

## Numeric coverage

[County data](county.csv) contain all 21 published county means in kBq/m². The largest reported county average is Västernorrland (27.872). Gävleborg is 13.112. Local maxima and county averages can give different orderings. These are surface-equivalent deposition estimates, with no individual absorbed dose or uncertainty distribution supplied here.

- **Open reuse option.** [Tondel et al. (2022), Table 2](https://doi.org/10.1016/j.scitotenv.2022.156349), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). [Two-decimal extract](check_2022.csv) retains the first 21 county names and Cs-137 averages, omitting historical aliases and snow factors. Reference date 1 May 1986. Credit the authors and indicate modifications. The license applies to this article extract, with no implied grant for underlying survey products.
- **Higher precision.** [Tondel, Gabrysch, Rääf and Isaksson, 20 January 2025](https://doi.org/10.33063/diva-544175), appendix A.1, Table 7 (p. 15) and Table 8 (pp. 16–22). The extractor selects geographic identifiers and numeric Cs-137 coefficients only. The [companion methods](https://doi.org/10.1097/HP.0000000000001998) define the county and municipal averages. All 21 county values agree with 2022 within 0.005 kBq/m². These sources share inputs. This checks transcription and scale, without independent measurement validation. Public PDF access verified. No explicit reuse license verified for the report or its complete municipal table. Use the licensed version above for redistribution.
- **Provenance.** Table 7 cites Byström (2000), SGU/SGAB flights from 1986 through 2000 commissioned by SSI, and Tondel et al. (2022). This is reconstructed fallout referenced to 1986. No claim that all flights took place in 1986. Weighting, survey uncertainty and exact boundary vintage require confirmation. The county reference date comes from 2022. The municipal table lacks an equally explicit date.

## Geographic issue

Extraction produced 290 unique municipality codes with all 21 parent codes represented. The only prefix discrepancy is Heby, 0331, assigned to county 19 in Table 8. The prefix indicates county 03 following the 2007 transfer. Preserve source values. The [SE01 boundary audit](../../PLAN.md) uses a different assignment. Do not infer how Heby was weighted in Table 7. Before linkage obtain consistent territorial definitions or predefine exclusions and alternative reaggregation with documented weights. An unweighted average of municipalities cannot be assumed to reproduce the county mean.

## Reproduction

Run from this directory with Python 3 and Poppler installed. Keep the full municipal extract local. The script validates the source digest, row counts and code uniqueness. It preserves source parents, normalizes Unicode and pads codes. Read codes as strings.

```sh
d=$(mktemp -d)
curl -fLsS 'https://www.diva-portal.org/smash/get/diva2:1917037/FULLTEXT01.pdf' -o "$d/source.pdf"
python extract.py "$d/source.pdf" "$d"
cmp county.csv "$d/county.csv"
sha256sum "$d"/*.csv
```

| File | SHA-256 |
|---|---|
| source.pdf | 57697e6460833b2f84c98a7306fe700c20638f93f3fdc8b81fca5ebad1898a07 |
| county.csv | 9546e34520566ef11131fa760192e4a495812f0bbd7dbbd1ca351ca00efbb68f |
| municipality.csv | 2d3de092297dc09b0ffb81ffcc5ace3f3d5b3c4dedfefa3bd6c887253e142c52 |

## Other routes checked

Targeted searches covered Swedish and English variants of Cs-137, nedfall, kommunmedelvärden, deposition, Sweden, Chernobyl and Tjernobyl. This was source discovery outside the paused review.

- The [SSM inventory](../../ENVIRONMENT.md), historical SSI report 2002:06 and SSM searches did not yield a more complete verified numeric county download. No tile extraction.
- Environmental fields in [2014](https://doi.org/10.1007/s00411-014-0545-6) and [2023](https://doi.org/10.1097/EE9.0000000000000277) did not supply the required nationwide means. [Chaiko (2012), appendix 3](https://stud.epsilon.slu.se/4798/1/chaiko_y_120913.pdf) reports eight county means in Bq/m² with a different reference date and values. Keep separate.
- [SND](https://researchdata.se/en/catalogue/dataset/ecds0062-1) lists a 50 km six-hourly simulation. The [DataCite query](https://api.datacite.org/dois?query=chernobyl%20sweden%20deposition) returned zero records. Zenodo API access returned HTTP 403 and indexed search did not identify a matching file. These checks cannot establish absence.
