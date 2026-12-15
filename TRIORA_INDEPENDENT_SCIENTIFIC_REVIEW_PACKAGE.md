# TRIORA Independent Scientific Review Package

**Release-candidate software version:** `0.1.0`  
**Status:** Technically complete; publication and ownership authorization pending

This package is for independent technical and scientific review. It does not
claim diagnostic accuracy, clinical validity, clinical readiness, or patient
benefit. Synthetic results are software evidence only.

## 1. Technical architecture

TRIORA separates source ingestion, schema and quality validation, provenance,
explicit approval, disease-specific exploratory analysis, and aggregate output.
The primary implementation boundaries are:

| Module | Responsibility |
|---|---|
| `triora/ingestion.py` | Read supported CSV/XLS/XLSX inputs; validate cataloged schemas; report missingness and invalid values; preserve source bytes. |
| `triora/registry.py` | Record source metadata, hashes, validation, approvals, warning acknowledgement, and run history in a local SQLite registry. |
| `triora/row_classification.py` | Fail-closed classification of adenomyosis mixed-source rows. |
| `triora/research_analysis.py` | Disease-specific exploratory descriptive and comparative adapters. |
| `triora/analysis.py` | Recheck approval, source hash, access scope, validation status, warning acknowledgement, and output scope. |
| `triora/cli.py` | Local ingest, registry, approval, and run commands. |
| `triora/thyroid.py` | Strict thyroid0387 parser and corrected-generation behavior. |
| `triora/version_stability.py` | Schema-aware cross-version comparability reporting. |

The detailed architecture is in
[TRIORA_TECHNICAL_ARCHITECTURE.md](TRIORA_TECHNICAL_ARCHITECTURE.md).

## 2. Research methodology

The intended research workflow is:

1. Acquire and document an authorized source.
2. Hash the source and verify it against the local registry.
3. Select a versioned condition-specific schema.
4. Validate required columns, role assignments, allowed values, missingness,
   identifier/target/leakage risks, duplicates, and row eligibility.
5. Keep a source version pending until an explicit authorized reviewer and
   separate documented permission decision are available.
6. Run only aggregate exploratory routines.
7. Record run identity, source hash, software/pandas versions, validation
   report, and aggregate outputs.
8. Preserve uncertainty and limitations.

No merge, patient-level export, model training, diagnostic classifier,
cross-dataset pooling, or clinical-performance estimate is performed in the
approved aggregate route.

## 3. Disease-specific workflows

### PCOS

- Identifier fields are excluded.
- `PCOS (Y/N)` is marked `target_unvalidated`.
- Numeric variables receive descriptive summaries and selected exploratory
  group comparisons.
- Categorical variables receive frequencies.
- Source-label `0` and `1` are not relabelled as validated clinical groups.
- Group comparisons are explicitly exploratory and use source-label direction
  notation.

The original source and classification criteria remain unverified. No clinical
group interpretation is supported.

### Thyroid

- Continuous fields receive descriptive summaries.
- Allowed categorical values are summarized by count and percentage.
- `MISSING` and `UNKNOWN` are separate rows.
- Every percentage uses all input rows as the explicit denominator.
- Unknown values are never mapped to known categories.
- Unknown thyroid categories generate warnings requiring explicit recorded
  acknowledgement.
- Invalid values outside the policy remain hard failures.

### Endometriosis

- Documented leakage variables are excluded.
- Stage is a target marked unvalidated.
- Continuous fields receive descriptive summaries.
- Exploratory group comparisons and FDR-BH-adjusted p-values are reported
  only for declared compatible fields.
- Stage validity and target leakage remain unresolved.

### Adenomyosis

- Patient-like, glossary, blank, ambiguous, and duplicate-identifier rows are
  classified separately.
- Ambiguous rows reject ingestion.
- Duplicate serial or CR identifiers reject ingestion and downstream analysis.
- Glossary and blank rows are excluded.
- Eligible rows proceed only as aggregates.
- Identifier fields are not exported as summary variables.

Structural patient-like classification is not patient authentication or
clinical validation.

The complete disease matrix is in
[DISEASE_SPECIFIC_VALIDATION_MATRIX.md](DISEASE_SPECIFIC_VALIDATION_MATRIX.md).

## 4. Statistical calculations

Method definitions are in
[TRIORA_STATISTICAL_METHODS.md](TRIORA_STATISTICAL_METHODS.md).

- Continuous summaries: count, mean, sample standard deviation, median, IQR,
  minimum, and maximum.
- Categorical summaries: category count and percentage.
- Missingness: count and percentage for each field.
- Mann-Whitney U: two-sided rank comparison for explicitly declared groups.
- Rank-biserial effect size: aligned to the declared group direction.
- FDR-BH: false-discovery-rate adjustment within the declared comparison
  family.
- Bootstrap median difference: 2000 deterministic resamples, seed `20261213`,
  percentile interval for group 1 minus group 0.
- IQR screen: 1.5-IQR exploratory flag; source observations are retained.

P-values, confidence intervals, and effect sizes do not establish clinical
importance, causality, diagnosis, or clinical validity.

## 5. Data validation and rejection rules

- Missing required columns: hard failure.
- Unexpected or duplicate column names: hard failure.
- Invalid continuous/count/ordinal values: hard failure.
- Invalid non-thyroid categorical values: hard failure.
- Unknown thyroid categorical values: warning only; explicit acknowledgement
  required before analysis.
- Empty dataset or unexpected row count: hard failure.
- Identifier columns in public inputs: public-scope rejection.
- Adenomyosis ambiguous or duplicate records: hard failure.
- Source hash mismatch: re-ingestion and analysis gate failure.
- Existing approval with unpersisted warning acknowledgement: analysis gate
  failure.
- Public approval metadata and access scope require separate review.

The local registry records supplied approver and permission metadata but does
not authenticate approver identity or independently verify a permission
reference.

## 6. Provenance and reproducibility

[TRIORA_REPRODUCIBILITY_GUIDE.md](TRIORA_REPRODUCIBILITY_GUIDE.md) defines
environment and execution steps.

- Source SHA-256 is checked on ingestion and rechecked during analysis.
- Schema versions are registered.
- Permission status and access scope are local metadata, not independent
  evidence of rights.
- Warning codes and acknowledgement state are persisted.
- Aggregate outputs include source hash, run ID, validation report, Python
  version, and pandas version.
- Run IDs and timestamps vary; statistical values derive from unchanged inputs.
- Bootstrap calculations use an explicit seed.
- Synthetic demonstrations use temporary generated files and clear labels.

The original datasets and historical outputs remain outside Git and must not
be copied into public repositories.

## 7. Synthetic demonstration

Run:

```powershell
python -m scripts.run_synthetic_demo --output-dir synthetic-demo-output
```

The demonstration covers PCOS, thyroid, endometriosis, and adenomyosis.
Generated values are invented. It does not read the original datasets or invoke
the genuine permission/approval route. Every output is prefixed
`SYNTHETIC_ONLY_`. The output directory must be new or empty.

Synthetic evidence establishes only software behavior for the generated inputs.

## 8. Test and release evidence

The final Python 3.12.16 full/public-CI runs and clean-environment lock check
are recorded in [END_TO_END_TEST_EVIDENCE.md](END_TO_END_TEST_EVIDENCE.md)
and [TRIORA_FINAL_RELEASE_AND_SCIENTIFIC_REVIEW_REPORT.md](TRIORA_FINAL_RELEASE_AND_SCIENTIFIC_REVIEW_REPORT.md).

## 9. Limitations and future validation

[TRIORA_LIMITATIONS_AND_RISKS.md](TRIORA_LIMITATIONS_AND_RISKS.md) and
[TRIORA_SCIENTIFIC_REMEDIATION_REPORT.md](TRIORA_SCIENTIFIC_REMEDIATION_REPORT.md)
provide the complete risk register.

Required future scientific evidence includes:

- Canonical source and validated classification criteria for PCOS `0/1`.
- Verified thyroid diagnosis-code and source provenance.
- Endometriosis stage validity and leakage assessment.
- Independent clinical comparison evidence for adenomyosis if used for
  validation.
- Source/population, consent, de-identification, and permission verification
  for every real dataset.
- Independent scientific replication on authorized external data.
- External review of assumptions, denominator choices, units, missingness, and
  effect interpretation.

## 10. Publication and intellectual-property gate

The current repository has no active software license and no completed file
approvals. The 44-file register remains unapproved. Apache-2.0 is a preferred
candidate only; it is not activated. No copyright-holder identity or explicit
license authorization is evidenced.

The safe public content remains limited to the exact human-approved file set.
Datasets, derived outputs, notebooks, registries, credentials, local
environments, Git metadata, and internal audit reports are excluded.
