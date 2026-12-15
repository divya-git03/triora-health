# TRIORA Statistical Methods

## Descriptive methods

Continuous variables use sample size, mean, sample standard deviation, median,
IQR, minimum and maximum. Missing values are counted and reported by percentage.
Categorical variables are summarized by category frequency and percentage.
For PCOS and adenomyosis disease-specific output, category frequencies include
an explicit `MISSING` row and use all input rows as the denominator. These
denominators are not a substitute for a clinically validated target or cohort.
Thyroid categorical summaries include schema categories, `MISSING`, and
`UNKNOWN`; each percentage uses all input rows as its explicit denominator.
Unrecognized thyroid values remain unchanged in the input and are not mapped
to known categories. Their category-specific use is excluded unless separately
justified.

## Mann-Whitney U

For a documented exploratory two-group comparison:

- The Mann-Whitney U statistic compares ranks between the two groups; the
  interpretation as a location shift requires similarly shaped group
  distributions.
- The two-sided test evaluates evidence against the equal-distribution null
  under the test's assumptions; it is not, by itself, proof of a clinical
  effect or a pure difference in medians.
- Effect size: rank-biserial for the explicitly named direction.
- Ties and small samples must be interpreted with caution.

## PCOS source-label comparisons

The `PCOS (Y/N)` field has unverified source provenance, semantics, and
classification criteria. Comparisons use only neutral source labels `0` and
`1`; they are marked exploratory and must not be interpreted as validated
clinical groups, diagnostic evidence, or clinical validity.

## Bootstrap median differences

Percentile bootstrap intervals use 2000 deterministic resamples with seed
20261213. The interval is for the median of group 1 minus the median of group 0.
It is not a causal effect or diagnostic interval.

## FDR-BH

Benjamini-Hochberg false-discovery-rate adjustment is applied within the
declared family of comparisons. It does not make an exploratory finding
clinically confirmed.

## IQR screening

The 1.5-IQR screen is descriptive and does not establish invalidity. Original
observations are retained and never deleted automatically.

## AMH and FSH/LH

AMH column agreement is reported as a paired difference only. It does not prove
independent validity without source provenance.
FSH/LH consistency is the absolute difference between the reported ratio and
FSH divided by LH, with zero denominators excluded.
