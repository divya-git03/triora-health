# TRIORA Final Scientific Validation Report

Audit date: 2026-12-13

## Scope and status

This report distinguishes code presence, executed behavior, passing tests,
independent mathematical verification and clinical evidence. It does not claim
clinical validity or diagnostic accuracy.

## Repository state

The repository was already uncommitted/entirely pre-existing files in the current
workspace. This validation did not commit or publish anything and did not alter
source datasets or historical research outputs.

## Implemented and executed

- Controlled CSV/XLS/XLSX ingestion exists.
- SQLite provenance, approval and run registry exists.
- Source SHA-256 and hash-change checks execute.
- Adenomyosis 30/18/3 classification executes against the actual source.
- Disease-specific PCOS, thyroid and endometriosis adapters execute.
- Third-party Actions are pinned to verified commit SHAs.
- Aggregate-only and identifier-exclusion checks execute.
- Bootstrap, Mann-Whitney and FDR-BH code executes in synthetic and source tests.

## Scientific audit findings

### PCOS

Verified against the source:

- 541 rows and 45 columns.
- AMH columns each contain 540 observations.
- The paired column difference is not independent validation.
- Pulse header has trailing whitespace in the raw source and is normalized.
- Both beta-HCG fields exist and are distinct.
- Progesterone `PRG(ng/mL)` is continuous.
- Numeric categorical variables are not treated as continuous in the category
  frequency implementation.

Independent SciPy verification produced the 12 advertised group comparison
p-values and rank-biserial sign aligned with PCOS versus control. The full BH
adjusted values were recorded. Legacy numerical output was not diffed file-by-file,
so equivalence remains unverified.

### Thyroid

- Strict parser parsed 9172 records.
- Diagnosis and Comment_Status remain excluded as target variables.
- No diagnosis code is converted into a confirmed disease label.
- Four ages are outside 0-120, including 65526.
- The original source and existing corrected file were not modified.

### Endometriosis

- Source has 5000 rows and binary stage counts 2750/2250.
- Stage is unvalidated and excluded from software-facing output.
- CA-125, CRP and symptom variables are leakage-screened.
- Independent SciPy/Pandas calculations produced stage1-minus-stage0 median
  differences and two-sided Mann-Whitney p-values for exploratory variables.
- Bootstrap intervals use a fixed seed and stage1 median minus stage0 median.

### Adenomyosis

- 51 source rows classify as 30 patient-like, 18 glossary and 3 blank.
- Ambiguous rows reject analysis.
- Duplicate serials reject rather than delete.
- No diagnostic model or comparison group was created.

## Independent statistical verification

Direct read-only calculations verified:

- Mann-Whitney U two-sided p-values.
- PCOS rank-biserial direction and BH-adjusted p-values.
- Endometriosis rank-biserial direction stage1-minus-stage0.
- Median bootstrap percentile interval direction.
- IQR and descriptive formulas.
- Source sample sizes and classification counts.

The following remain not independently verified:

- Exact numerical equivalence to legacy CSV outputs.
- AMH clinical provenance.
- Kruskal-Wallis use because no appropriate analysis currently invokes it.
- External reference implementation for bootstrap percentile intervals.
- Chi-square/Fisher exact results because no new adapter invokes them.

## Aggregate and privacy status

Aggregate run artifacts exclude identifiers, unvalidated targets and declared
leakage fields. Source datasets and SQLite registries are not upload allowlist
members. Small subgroup disclosure thresholds remain a governance decision.

## Limitations

No data is clinically validated by the software. P-values and confidence intervals
are exploratory. Dataset compatibility and biological/clinical interpretation
require domain-owner review.
