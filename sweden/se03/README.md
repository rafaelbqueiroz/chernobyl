# SE03 · Statistical power and causal identifiability

**Unreleased · 27 December 2026 · Confirmatory analysis stopped before SE04**

[Plan committed before simulations](https://github.com/rafaelbqueiroz/chernobyl/commit/5af3b53d639f9993601ce2cefeba5e3569b71926) · [Protocol §9](../../PROTOCOL.md) · [Population alignment](GEOGRAPHY.md)

The main design could detect only large imposed increases under stable conditions. It failed the false-positive limit under two trend scenarios. All three methods covered the single [1978 group placebo](placebo.csv). None controlled false positives across all future scenarios. The earlier SE02 winner stays primary. No later Swedish diagnoses were read. All 1986–2017 labels below refer to simulations.

## How large an increase would be detectable?

Minimum sustained increase in high counties at **80% / 90% power**, conditional on stable rates and five years of latency. Values are percent changes from simulated no-intervention means during active years. Only five years are active in the first window. Values above 100% imply more than doubling.

| Window | County-trend DiD | Bayesian space-time | Ridge synthetic control |
|---|---:|---:|---:|
| 1986–1995 | 102.4 / 116.0 | 64.3 / 73.4 | 54.1 / 62.3 |
| 1996–2005 | 81.3 / 92.3 | 44.4 / 50.1 | 26.7 / 30.5 |
| 2006–2017 | 113.0 / 128.0 | 59.8 / 67.5 | 24.9 / 28.6 |

With immediate onset, DiD thresholds were 51.1 / 58.2, 81.4 / 91.8 and 113.1 / 128.3. Onset after ten years leaves the first window unexposed. The first-window MDE is then undefined. When all years are active the theoretical power is the same across lags. Independent arrival draws explain small numerical differences.

In the middle window under the five-year stable scenario, a 10% increase yielded **2.16%** positive rejection for DiD. Even 30% yielded only 11.4%. The 80% MDE was 81.27% (95% Monte Carlo interval 80.32–82.30%). The interval quantifies evaluation simulation noise conditional on calibration and assumed parameters. It excludes design and exposure uncertainty.

[Power at seven increases and both MDEs](power.csv) · [Monte Carlo precision](precision.csv) · [Bias and false positives](null.csv)

## Long-term stress test

Probability of at least one two-sided false positive across three windows, by method. The last columns describe the DiD final window only. Bias is the mean signed gap divided by expected counts, in ratio units.

| No-intervention scenario | DiD | Bayesian | Ridge | Late DiD false positives | Late DiD bias |
|---|---:|---:|---:|---:|---:|
| Stable | 2.76% | 3.60% | 4.86% | 1.48% | −0.016 |
| Continuing log slopes | 8.48% | 27.28% | 74.06% | 7.68% | −0.048 |
| Slowing slopes | 4.68% | 7.80% | 43.96% | 3.44% | −0.055 |
| Return toward county level | 14.58% | 14.84% | 6.42% | 11.48% | −0.067 |
| Fixed SE02 log slopes | 3.66% | 24.04% | 99.88% | 3.14% | −0.188 |

For DiD with return toward baseline, window-specific false positives rose from 5.80% through 11.10% to 11.48%. Under slowing trends, the five-year-lag middle-window MDE was 79.4% at 80% power. Under return it was nominally 92.5%, but that scenario failed calibration. A small average bias can conceal substantial variation across panels. A low FPR with wide intervals can coexist with poor power. Under fixed slopes the three high counties happen to have negative historical slopes. Projecting these noisy estimates for decades is an intentionally severe stress, without evidence that they persisted.

The 7.5% family ceiling is a design tolerance. Nominal family alpha is 5%. No scenario-specific recalibration, model replacement or search for a smaller MDE followed the results. A failed scenario makes its nominal MDE unsuitable for confirmatory planning. An MDE is a probability threshold under specified alternatives. It cannot establish a minimum biological effect, rule out smaller effects or solve confounding.

## Simulation specification

1. Select the [locked groups](PLAN.md) from published deposition categories. Only baseline counts and population estimates from [SE01](../README.md) enter the power inputs alongside the frozen county lists and SE02 graph. Use national pooled training age-sex rates across all 21 counties. For the group placebo use actual annual offsets and 1970–1977 training. Hide all three high series from 1978 onward. For future simulations repeat each county's mean annual expected count E from 1970–1985 throughout all 48 years. The county level is (training cases + 10)/(training expected + 10). Draw new baseline and follow-up counts each time. This averages over repeated training samples.
2. Draw independent Poisson counts with means E × level × exp(b × clock). The training clock runs from −7.5 to 7.5. Stable panels set the clock to zero. Continuing panels extend it by h years after 1985. Slowing panels add 8 × (1 − exp(−h/8)) to 7.5. Return panels use 7.5 × exp(−h/8), reverting toward each county's own central level. Draw independent normal slopes with mean zero and SD 0.02. The fixed stress instead continues the [SE02 slopes](../se02/slopes.csv). Eight years is an illustrative time scale. These scenarios do not model migration, changes in screening, extra-Poisson shocks, evolving populations or donor exposure.
3. Refit each [SE02 specification](../se02/README.md) on each panel with 16 training years. Apply the expected-count-weighted donor trajectory plus the individual fitted linear difference for DiD. Ridge retains penalty 4 and unconstrained signs. The Gaussian model uses the induced graph of the 16 included counties, with all high follow-up outcomes masked jointly. Condition on pre-period and contemporaneous donor observations. Keep nonnegative predictions. Pool high observed minus predicted counts, dividing by total high expected counts for reporting. Additive trend extrapolation uncertainty grows with horizon. This design differs from rotating a single target among 20 donors in SE02.
4. Use independent stable calibration samples (5,000 panels, seeds 3080 for placebo and 3100 for future windows). Take rank 4,918 of 5,000 absolute errors in each window and method, using the same conservative threshold convention for the single placebo. Reject for absolute errors strictly above the threshold. Evaluate 5,000 panels per scenario in table order, seeds 3101–3105. Report any-window error per method. Maximum evaluation SE for a proportion is 0.71 percentage points. Calibration randomness is additional. The three methods are never searched for a significant result.
5. Add independent Poisson excess events in active high years only. Their window mean is the relative increase times the summed active counterfactual mean. Conditional on the null gap, calculate the integer number of extra cases needed to exceed the positive threshold. Draw the waiting time to that event in a unit Poisson process using the gamma quantile (seeds 3201–3205). Divide by the active mean to get each panel's crossing increase, zero for an existing positive flag. This simulates each marginal power curve monotonically without a 30% cap or linear extrapolation. It does not simulate joint alternative power across windows or methods. Report crossing fractions at 1, 2, 5, 10, 15, 20 and 30%, and order statistics 4,000 and 4,500. Use binomial order statistics for quantile uncertainty.
6. The plan fixed the groups, windows, drift families, simulation counts, thresholds and stopping rules. Seeds, eight-year decay constant and numerical implementation details were recorded in code. The illustrative 10% planning target is a design choice. No external registration or independent validation has occurred.

## Reproduction

From this directory with the [SE01 dependencies](../requirements.txt) installed, run the following offline. See the separate geographic instructions to rebuild the population audit.

```sh
export OPENBLAS_NUM_THREADS=1
python simulation.py
python -m unittest
```

CSV power and error rates are fractions. MDE and precision columns are percentages. The family flag refers to the given scenario and method only. The five scenario labels are flat, continue, slow, return and fixed. No rows are reported for a lag covering an entire window.
