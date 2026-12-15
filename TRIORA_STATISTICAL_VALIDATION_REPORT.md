# TRIORA Statistical Validation Report

## Scope

TRIORA implements descriptive statistics and rank-based exploratory analyses.
It does not implement a classifier, calibration model, ROC/PR analysis,
confusion matrix, sensitivity/specificity, or train/test pipeline.

## Verified calculations

| Calculation | Implementation | Independent check | Status |
|---|---|---|---|
| Continuous mean, SD, median, IQR, min, max | `_numeric_stats` | Synthetic focused tests | Implemented/tested |
| Missing count and missing percentage | `_numeric_stats`, validation report | Synthetic tests; denominator reviewed | Implemented/tested |
| Thyroid categorical counts/percentages | `_thyroid_analysis` | Four-category synthetic and known/unknown/missing test | Implemented/tested |
| PCOS categorical counts/percentages and MISSING | `_categorical_frequency_rows` | New synthetic test | Corrected/tested |
| Adenomyosis categorical counts/percentages and MISSING | `_categorical_frequency_rows` | New synthetic test | Corrected/tested |
| Mann-Whitney two-sided p-value | `scipy.stats.mannwhitneyu` | Direct SciPy check: group 0 [20,21,22], group 1 [30,31,32], p=0.1 | Computationally verified |
| Rank-biserial effect | `2*U1/n1n0 - 1` | Independent calculation = 1.0 for fully separated example | Computationally verified |
| FDR-BH | `statsmodels.stats.multitest.multipletests` | Single p=0.1 remained 0.1 | Computationally verified |
| Median difference | `group1 median - group0 median` | Independent calculation = 10.0 | Verified for example |
| Endometriosis bootstrap percentile interval | Seeded NumPy resampling, 2000 iterations | Existing test verifies low/high and direction | Implemented/tested |
| Adenomyosis duplicate detection | Serial and CR duplicate masks | Synthetic duplicate tests | Implemented/tested |
| Thyroid unknown warning gate | Registry/analysis warning acknowledgement | Synthetic pass/block test | Implemented/tested |

## Independent example

For two synthetic groups:

- Group 0: [20,21,22]
- Group 1: [30,31,32]

The independent calculation returned:

- Mann-Whitney p: `0.1`
- Rank-biserial effect: `1.0`
- FDR-BH adjusted p: `0.1`
- Median difference: `10.0`

This validates the arithmetic for a simple fully separated example. It does not
validate a biological effect or cohort.

## Denominator findings

### Thyroid

Known, `MISSING`, and `UNKNOWN` category rows use `len(frame)` as the explicit
all-row denominator. The unknown value is not mapped to a known category.

### PCOS

Categorical percentages use all rows. The new frequency helper emits missing
explicitly. Numeric continuous missingness remains the literal missing count;
invalid values should be rejected at ingestion for validated allowed values.

### Endometriosis

Continuous summary missing count is frame-column missingness. Group
comparisons use complete observed values only. The report should state that
group n is pairwise observed, not all source rows.

### Adenomyosis

Continuous fields are now limited to the schema's `continuous` fields
(`age`, `hemoglobin`). Schema-categorical fields receive frequencies, including
`MISSING`, and all-row denominators. Identifier fields are excluded.

## Statistical limitations

- Mann-Whitney p-values do not establish location shifts unless distribution
  shape assumptions are considered.
- Effect sizes describe rank separation, not probability of causality or
  clinical response.
- FDR-BH is family-wise only for the explicitly listed comparisons.
- No confidence intervals are calculated for means or proportions.
- No calibration, ROC-AUC, PR-AUC, or predictive performance is present.
- Missing data are omitted by complete-case numeric comparisons without
  demonstrating missingness-at-random assumptions.
- Small groups and ties require cautious interpretation.
- Multiple repeated analyses can introduce additional multiplicity that is not
  automatically covered unless the family is documented.
- Subgroup analysis is not validated with population weights or repeated
  clinical sampling.
