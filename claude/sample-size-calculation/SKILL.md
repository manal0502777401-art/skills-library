---
name: sample-size-calculation
description: Plan and justify the sample size of a nursing study (power analysis, survey precision, qualitative information power) with reproducible R or G*Power settings and ethics-ready text. Use for حجم العينة، تحليل القوة، sample size.
---

# Sample-size calculation and justification

Adapted for Dr. Manal from `calc-sample-size` in Aperivue/medsci-skills (MIT). No
external scripts: calculations are done with R (`pwr`, `pwrss`, `WebPower`) or given as
G*Power settings she can reproduce herself.

## 1. Ask (once) for
Design and primary outcome; the main test/model; expected effect (from a pilot or a
cited study, never assumed silently); α (default 0.05, two-sided); power (default 0.80
or 0.90); number of groups/predictors; expected attrition or non-response; cluster
structure (wards/hospitals) if any.

## 2. Decision tree
| Aim | Method |
|---|---|
| Estimate a prevalence/mean (survey) | Precision formula n = Z²p(1−p)/d², finite population correction if the population is known (e.g. all nurses in a hospital) |
| Compare two means / pre-post | t-test (independent / paired), Cohen's d |
| Compare ≥3 groups | One-way ANOVA, Cohen's f |
| Association of categories | χ², Cohen's w |
| Correlation | Pearson r |
| Multiple / logistic regression | Cohen's f² for linear; events-per-variable (≥10–20) or Riley et al. for logistic |
| Repeated measures / quasi-experiment | RM-ANOVA or mixed model, include correlation among measures |
| Mediation / SEM / CFA | Monte Carlo or rules (≥200 and ≥10 per parameter), state the rule |
| Instrument validation | COSMIN: ≥100 adequate, ≥7 × items for factor analysis |
| Cluster samples | Inflate by design effect 1 + (m − 1)·ICC |
| Qualitative | Information power (Malterud 2016) or saturation; no power analysis |

## 3. Outputs
- The calculation with every input and its source, the raw n, then n after attrition.
- Reproducible code (R) and the equivalent G*Power menu path and values.
- Ready text for the Methods and the ethics application, e.g. "A priori power analysis
  (G*Power 3.1) for … with d = 0.5 (based on [ref]), α = .05 and power = .80 indicated
  … participants; allowing for 20% attrition, … were recruited."
- A sensitivity line: the smallest effect detectable with the n she can realistically get.

## Rules
Never back-calculate power after the study to excuse a small sample (post-hoc power);
report confidence intervals instead. Flag effect sizes taken from unrelated populations.
