# TRIORA Corrective Implementation Report

Date: 2026-12-13

Scope: corrective implementation for the four priorities identified in the
independent implementation audit. Existing research scripts and source datasets
were preserved. No commit, push, release, GitHub upload or publication was
performed.

## 1. Files inspected

Key implementation and test files inspected before and during correction:

- `triora/ingestion.py`
- `triora/analysis.py`
- `triora/registry.py`
- `triora/cli.py`
- `triora/__init__.py`
- `triora/config/dataset_schemas.json`
- `tests/test_ingestion.py`
- `tests/test_schema_catalog.py`
- `scripts/validate_public_dataset.py`
- `scripts/run_public_analysis.py`
- `.github/workflows/research-pcos.yml`
- `.github/workflows/research-thyroid.yml`
- `.github/workflows/research-endometriosis.yml`
- `.github/workflows/research-adenomyosis.yml`
- `.github/workflows/publish-public-analysis.yml`
- `prepare_triora_final_validation.py`
- `04_fix_thyroid.py`
- `notebooks/analysis/adenomyosis_cleaning.py`
- `notebooks/analysis/adenomyosis_followup_audit.py`
- `notebooks/analysis/adenomyosis_eda.py`
- `notebooks/analysis/endometriosis_analysis.py`
- `notebooks/analysis/analysis/pcos_validation.py`
- `notebooks/analysis/analysis/notebooks/analysis/pcos_group_comparison.py`
- `notebooks/analysis/analysis/notebooks/analysis/notebooks/analysis/analysis/pcos_statistical_tests.py`
- `notebooks/analysis/analysis/notebooks/analysis/notebooks/analysis/analysis/notebooks/analysis/thyroid_dataset_inspection.py`
- `visualizations/notebooks/analysis/endometriosis_visualization.py`

Original source and derived files inspected:

- `datasets/PCOS Dataset.csv`
- `datasets/endometriosis_data.csv`
- `datasets/adenomyosis data file 1.csv`
- `datasets/processed/adenomyosis_clean.csv`
- `datasets/thyroid/thyroid0387.data`
- `research_results/thyroid0387_corrected.csv`

## 2. Files modified

### Implemented in this correction stage

- `triora/row_classification.py`
  - Added explicit Adenomyosis row classification.
- `triora/research_analysis.py`
  - Added disease-specific exploratory PCOS, thyroid and endometriosis analysis
    adapters, plus 30-patient-only Adenomyosis descriptive routing.
- `triora/thyroid.py`
  - Added strict thyroid record parsing, age-anomaly reporting and deterministic
    corrected-file generation.
- `triora/ingestion.py`
  - Added category-aware validation, Adenomyosis filtering, ambiguous-row
    rejection and thyroid age-range validation.
- `triora/analysis.py`
  - Added routing to the disease-specific research adapters and Adenomyosis
    eligible-row filtering.
- `triora/__init__.py`
  - Exported the new classification and thyroid helpers.
- `tests/test_corrective_regression.py`
  - Added corrective behavioral regression coverage.
- Five workflow YAML files
  - Pinned all verified third-party actions to immutable commit SHAs and added
    `persist-credentials: false` to checkouts.

Legacy original scripts and all source datasets were not deleted or edited.

## 3. Adenomyosis classification results

The source is treated as a mixed structure, not as 51 patient observations.

Classification rules:

1. **Blank:** all source values are missing.
2. **Glossary:** no serial, CR number or age; exactly one nonblank value; the
   lone value is in the glossary-bearing source structure.
3. **Patient-like candidate:** serial, CR number and age are present; serial is
   numeric and positive; age is numeric and nonnegative; at least 20 fields are
   nonblank.
4. **Ambiguous:** a row does not satisfy blank, glossary or patient-like rules.
5. **Eligible for analysis:** patient-like candidate with no duplicate serial
   and no ambiguous-source rows.

"Patient-like" does not mean "verified patient" and no clinical status is
inferred. The classification is explicitly auditable and serial-presence alone
is not sufficient.

Executed result for the existing source:

| Category | Count |
|---|---:|
| Patient-like candidates | 30 |
| Glossary rows | 18 |
| Blank rows | 3 |
| Ambiguous rows | 0 |
| Eligible candidates | 30 |
| Duplicate serial rows | 0 |

The shared analysis path now filters to eligible candidates for Adenomyosis.
Glossary and blank rows are excluded. Ambiguous rows fail closed. Existing
duplicate serials, if future input introduces them, reject analysis rather than
silently deleting observations.

## 4. Original-versus-new research analysis comparison

| Original analysis | New shared implementation | Executed | Numerical equivalence |
|---|---|---|---|
| PCOS descriptive summaries | Schema-driven continuous and categorical descriptive rows | Synthetic and actual-source adapter run | Not compared to a legacy run |
| PCOS AMH two-column comparison | Separate continuous summaries and paired column2-minus-column1 difference summary | Synthetic and actual-source adapter run | AMH provenance unresolved; no independent equivalence claim |
| PCOS FSH/LH consistency check | Absolute reported-minus-calculated ratio difference | Synthetic and actual-source adapter run | Legacy medians not reproduced as an equivalence run |
| PCOS IQR screens | 1.5-IQR exploratory flag count without deletion | Actual-source adapter run | Match of code formula; legacy output not diffed |
| PCOS pulse, beta-HCG, progesterone checks | Exact-name continuous summaries plus IQR flags | Synthetic and actual-source adapter run | Not numerically diffed against legacy output |
| PCOS Mann-Whitney and FDR-BH | Implemented for original 12 exploratory group comparisons | Synthetic tests; actual-source adapter run | Legacy output not independently diffed |
| Thyroid descriptive summaries | Continuous summaries for age, TSH, T3, TT4, T4U, FTI and TBG | Synthetic and actual-source corrected-file run | Formula implementation; no legacy diff |
| Thyroid strict source parsing | Exact 30-field parsing, record-ID extraction, diagnosis regex, deterministic output | Existing source parsed; 9172 records and 4 age anomalies reported | Existing 04_fix script not numerically diffed |
| Thyroid Diagnosis/Comment_Status | Excluded as unvalidated target features | Synthetic and source test | Verified by schema and output |
| Endometriosis descriptive analysis | Descriptive summaries for non-leakage variables | Actual-source adapter run | No legacy diff |
| Endometriosis unvalidated stage and leakage | Stage and leakage variables excluded from software-facing output | Synthetic and actual-source adapter run | Verified |
| Endometriosis Mann-Whitney/FDR-BH | Implemented for non-leakage continuous variables | Synthetic and actual-source adapter run | Legacy output not independently diffed |
| Endometriosis rank-biserial | Explicit stage-1-minus-stage-0 rank-biserial | Synthetic test | Not independently diffed against an external implementation |
| Endometriosis bootstrap median-difference CI | Deterministic 2000-iteration percentile bootstrap, stage-1 median minus stage-0 median | Synthetic test | Not compared to legacy output |
| Adenomyosis 30-patient descriptive analysis | Eligible rows only, identifiers excluded | Actual source classified; synthetic test | Processed 30-row legacy output not numerically diffed |

No original script was automatically invoked. Its outputs are preserved for a
future independent comparison.

## 5. Statistical corrections implemented

### PCOS

- Exact field names are preserved for pulse and both beta-HCG fields.
- AMH column agreement is reported as a paired column2-minus-column1 difference;
  it is not labelled independent validation until provenance is established.
- FSH/LH consistency reports absolute difference from the reported ratio.
- IQR is an exploratory flag only; no row deletion or observation alteration.
- Numeric-coded categorical variables remain categorical.
- `PCOS (Y/N)` remains target-unvalidated and is not emitted as an approved
  software target.
- Mann-Whitney rank-biserial direction is explicitly group-1 minus group-0.

### Thyroid

- Diagnosis and Comment_Status are excluded from software-facing features.
- Diagnosis values remain original codes; no code is converted into confirmed
  disease.
- Strict parsing rejects malformed field counts and missing record IDs.
- Age values below zero or above 120 are invalid.
- The existing source reports four age anomaly records, including 65526.
- Corrected-file generation uses the same parser and writes deterministically
  to an explicit output location.

### Endometriosis

- Stage is excluded from software-facing inputs.
- CA-125, CRP, symptom and mental-health fields are excluded from comparisons.
- Mann-Whitney U is exploratory.
- Rank-biserial is stage-1 minus stage-0.
- Bootstrap confidence intervals are percentile intervals for stage-1 median
  minus stage-0 median.
- FDR-BH is applied to the exploratory comparison p-values.

### Adenomyosis

- 30 eligible candidates enter descriptive analysis.
- Glossary and blank rows never enter the analyzed frame.
- Ambiguous rows reject the run.
- Identifiers remain separate.
- No healthy comparison or diagnostic classifier was added.

## 6. GitHub Action SHA verification table

Verified through GitHub repository tag refs:

| Action | Repository | Human release | Immutable commit SHA | Source |
|---|---|---|---|---|
| Checkout | `actions/checkout` | `v4` tag | `11d5960a326750d5838078e36cf38b85af677262` | GitHub tag ref API |
| Setup Python | `actions/setup-python` | `v5` tag | `a26af69be951a213d495a4c3e4e4022e16d87065` | GitHub tag ref API |
| Upload artifact | `actions/upload-artifact` | `v4` tag | `ea165f8d65b6e75b540449e92b4886f43607fa02` | GitHub tag ref API |

All three SHAs were verified as commit objects from the corresponding tag refs.
No SHA was guessed. Every workflow retains a human-readable version comment.

No third-party Actions other than these three appear in the five workflows.

## 7. Tests added

`tests/test_corrective_regression.py` adds:

- Actual-source Adenomyosis classification counts.
- Ambiguous and duplicate-serial rejection.
- Glossary/blank exclusion.
- PCOS identifier and target exclusion.
- Exact PCOS pulse and beta-HCG field configuration.
- PCOS AMH/FSH/ratio and categorical field behavior.
- Thyroid target exclusion.
- Malformed thyroid row rejection.
- 65526 age anomaly detection.
- Deterministic thyroid corrected-file generation.
- Endometriosis stage/leakage exclusion.
- Stage-1-minus-stage-0 median, effect and bootstrap CI direction.
- Immutable workflow Action references.

Existing tests continue to cover:

- CSV/XLS/XLSX readers.
- Source hash and source immutability.
- SQLite registration and duplicate versions.
- Approval gating.
- Public identifier rejection.
- Rejection reason logs.
- Aggregate artifact scope.

## 8. Test execution results

Ambient environment:

- 22 passed.
- 3 skipped.

Clean environment installed from `requirements.txt`:

- 24 passed.
- 1 skipped.
- Python modules compiled successfully.

The clean-environment skip is the XLS fixture test, because the clean
Statsmodels package did not contain the sought fixture path. XLS reading was
independently executed using an existing non-clinical Statsmodels XLS source
with explicit sheet selection:

- Multi-sheet XLS rejected without a sheet selection.
- `Monthly` sheet parsed successfully: 911 rows, 5 columns.

The suite did not modify source data.

## 9. Source integrity verification

Observed SHA-256 values:

| File | SHA-256 |
|---|---|
| `datasets/PCOS Dataset.csv` | `933df81b3a9d399acf61668f081fd1f62a84e325c3f931238be114565ad528cc` |
| `datasets/endometriosis_data.csv` | `0f296c2ca21d78f2ac772d1824efff003623f065cc42468d321f0b8dd9bd1252` |
| `datasets/adenomyosis data file 1.csv` | `cf33e39acf82747da66587a1a1d0676b5c0e315bcb299f653a80613775acf4aa` |
| `datasets/thyroid/thyroid0387.data` | `4a20d104d4607afd7b1a477af5aa4381a2027f36cc7027f44bc2bd5a50c6724d` |
| `research_results/thyroid0387_corrected.csv` | `a4e279648a37801f70e14fe5ab84eba204031dac2bdfdd0e4c949d54db1af737` |
| `datasets/processed/adenomyosis_clean.csv` | `fc80d249246b52c26b058ca7f37c4be2491fef1147b84687561c1b2752d3eeb7` |

Source hashes remained unchanged during tests. Temporary corrected files and
test registries were written outside source and existing research outputs.

## 10. Remaining scientific and security limitations

### High

- AMH column provenance remains unresolved; paired agreement is descriptive,
  not independent validation.
- Legacy numerical output was not independently diffed against the disease
  adapters. Numerical equivalence remains unverified.
- Endometriosis stage-generation and clinical validation remain unresolved.
- A GitHub environment named `research-analysis` does not prove required
  reviewers are configured; repository settings must enforce protected
  environment approval.

### Medium

- No external independence implementation was used to compare Mann-Whitney,
  rank-biserial or bootstrap percentile output.
- The Adenomyosis source is mixed and its 30 serial-bearing rows are
  patient-like candidates, not confirmed patient records.
- Aggregate subgroups can still be small enough for disclosure review.
- Python transitive dependencies remain version-pinned but not hash-pinned.

### Low

- The XLS test depends on a third-party package fixture and cannot be fully
  portable across clean environments.
- GitHub workflow environment protection settings cannot be independently
  confirmed from repository files.

## 11. Final readiness assessment

Status: **Safer and materially more complete, but not clinically ready and not
yet numerically equivalent to legacy pipeline results.**

Major changes:

- Adenomyosis row classification: Implemented and executed.
- Adenomyosis 30-patient eligibility: Implemented and verified in source.
- PCOS disease adapter: Implemented and executed against the existing source.
- Thyroid strict parser and age reporting: Implemented and executed.
- Endometriosis effect/CI direction: Implemented and synthetic regression passed.
- Third-party workflow SHAs: Implemented and SHA refs verified.
- Aggregate artifact/privacy gates: Preserved and tested.

Not verified:

- Exact numerical equivalence with existing legacy script outputs.
- AMH provenance and independent agreement.
- Clinical representativeness or validation for every disease dataset.
- External GitHub environment reviewer configuration.
- Independent statistical implementation equivalence for the new bootstrap and
  rank-biserial code.

No model was trained and no diagnostic performance or clinical validity claim
was introduced.
