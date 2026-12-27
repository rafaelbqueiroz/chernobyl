# Chernobyl and cancer | What can population records detect?

**Research in progress · Unreleased**

How large would a difference in cancer rates have to be for a study to detect it? This project starts with that question before attempting to interpret cancer incidence or mortality after the 1986 Chernobyl accident.

**The only completed quantitative analysis uses hypothetical event counts.** This repository contains no estimates of exposure, radiation-related cancer cases or deaths. No registry records have been analyzed. The protocol has not been formally preregistered or peer reviewed.

[Versioning](VERSIONING.md) · [Change history](CHANGELOG.md) · [Research protocol](PROTOCOL.md) · [Evidence and sources](EVIDENCE.md) · [Research log](RESEARCH_LOG.md) · [Contribution guide](CONTRIBUTING.md)

## What the calculation shows

Imagine two groups with equal person-time and **100,000 events combined**. If one group's rate were 1% higher, the specified test would detect the difference about **35%** of the time, conditional on that event total. About 65% of such tests would miss the difference. A missed difference would not establish equal rates.

| Hypothetical events across both groups | Smallest relative increase at 80% power | Power for a 1% increase |
|---:|---:|---:|
| 1,000 | 19.66% | 4.90% |
| 10,000 | 5.79% | 7.72% |
| 100,000 | 1.79% | 34.83% |
| 1,000,000 | 0.56% | 99.87% |
| 10,000,000 | 0.18% | >99.99% |

[Source C01](EVIDENCE.md) · [All 30 scenarios](power.csv) · [Calculation](power.py)

An event is one outcome, such as a diagnosis or a death, counted separately. The totals are neither population sizes nor historical counts. The calculation assumes independent Poisson counts and a two-sided test at a nominal 5% significance level. Discrete rejection thresholds explain why power can fall slightly below 5% for a small increase. Larger samples cannot correct screening differences, migration or exposure error.

## Reproduce the table

From the repository root in a fresh virtual environment, run the commands below. The reference run used Python 3.12.16 and SciPy 1.17.0.

```sh
python -m pip install -r requirements.txt
python -m unittest -v
python power.py
git diff --exit-code -- power.csv
```

The script overwrites the tracked CSV. The final command checks for changes against the Git index in a clean checkout. No random seed or external dataset is needed. See the [run record](RESEARCH_LOG.md) for the reference checksum.

## Scoping review in progress

[Read the pilot evidence map](review/README.md) and [inspect the screening register](review/records.csv). A capped discovery search identified 36 unique publications. Four reports were examined beyond their abstracts. Independent screening and broader retrieval remain pending.

## What happens next

The first proposed empirical step is a European feasibility assessment. It will check whether historical monitoring and cancer registries cover comparable places, years and populations. If they do not, the output will document those gaps. A worldwide estimate cannot be inferred from this pilot.

All project documentation, code comments and change descriptions are written in English. To cite a result, link to the exact commit and claim ID. To report an error, include the relevant file, evidence and suggested correction. Keep personal health information out of public issues.
