# SE01 · Boundary audit and locked baseline choices

27 December 2026 · Exploratory · Unreleased

This record follows extraction, schema checks and denominator reconciliation. It precedes the county heterogeneity calculations and the dedicated environmental search. It is not a prospective registration. F01 had previously exposed the project to one county's 1976–2017 tables. The present analysis uses fresh 1970–1985 requests, never those earlier tables. Historical reports were known. This is an outcome-window restriction, not full investigator blinding.

## Boundary decision before analysis

[Socialstyrelsen](https://sdb.socialstyrelsen.se/if_can/val.aspx) returns 21 county labels and a national row by sex, age and year throughout 1970–1985. Its [regional help](https://sdb.socialstyrelsen.se/pages/listinfo.aspx?amne=can&id=OMR&sprak=) describes geographic levels without guaranteeing a particular boundary vintage. County codes alone cannot validate population denominators.

[SCB changes](https://www.scb.se/contentassets/6a74a52b28994e2bbe23dcdd6754987c/kommunandringar1974-.pdf) and [regional codes](https://www.scb.se/contentassets/5f7f821206e24fc88501f4b6f5d1c559/mis1998_2.pdf) document administrative changes. We tested denominators against published thyroid rates, without using any outcome year after 1985.

- Skåne (12), formed from Kristianstad and Malmöhus in 1997, is already present. All 327 nonzero age-sex-year rates matched SCB county denominators to the displayed precision.
- Västra Götaland (14), formed in 1998 from Göteborgs och Bohus, Älvsborg and most of Skaraborg, also appears throughout. All 345 informative rates matched. Putting Habo and Mullsjö back into 14 from Jönköping (06) broke all 345 matches and all 162 in 06.
- For Uppsala (03) and Västmanland (19), none of 135 and 131 informative rates initially matched. Transfer Heby (0331) from 19 to 03 in SCB counts to reflect its 2007 reassignment. All 266 then matched. The English table note appears reversed. We follow SCB's Swedish change notice and the numerical checks. No cases were moved.
- SCB describes older regional vintages, including a parish-based adjustment to 1983. Use the downloaded codes and verify the age-specific rates rather than assuming a complete historical recode. Adjacent year-end means approximate person-years. Only 1969 year-end stocks initialize 1970.

The evidence supports retrospective presentation in the tested baseline. Zero cells cannot establish denominator alignment. Numerator address reassignment is not independently verified. A complete 1970–1997 recode or an absence of discontinuities across 1997/98 cannot be certified under the time restriction. Require archival mapping confirmation before extending the window.

## Statistical choices

- Use diagnosis 194, international incidence definition, all morphology groups. Pool 16 years. Indirect standardization by year, sex and 18 age bands. For each stratum distribute the sum of county cases proportionally to county person-years. Two additional national cases lack a county allocation in this reconciliation. Exclude them from both observed and reference counts. Do not impute residence.
- Report observed/expected ratios (SIR, null 1) with pointwise 95% exact Poisson limits treating expected counts as fixed. They are descriptive, since internal standardization induces dependence.
- Primary test: sum of county Pearson contributions. Calibrate under equal stratum-specific rates using 19,999 multinomial draws conditional on every stratum total, seed 197085. Use a plus-one Monte Carlo p-value at 0.05. Report a simultaneous null diagnostic using the maximum absolute standardized residual. Test heterogeneity, not spatial autocorrelation or causation.
- Secondary: repeat in 1970–1977 and 1978–1985, and exclude counties 03, 06, 12, 14 and 19 together, recomputing expected counts. Examine Spearman agreement across halves. Treat as sensitivity checks, not independent replication.
- Fit an exploratory nonspatial Poisson–Gamma empirical Bayes model with mean-one prior and marginal maximum likelihood precision. Report conditional 95% intervals. Avoid choosing a neighborhood graph from outcome patterns. Evaluate BYM2 only with validated period geography, a prespecified treatment of islands and prior sensitivity. No exposure fields are inputs.
