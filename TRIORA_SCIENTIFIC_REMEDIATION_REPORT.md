# TRIORA Scientific Remediation Report

## Decision

**READY FOR FURTHER INDEPENDENT SCIENTIFIC REVIEW**

This decision is not clinical validation, publication approval, redistribution
permission, or authorization to analyze restricted datasets. The source of the
PCOS target label and dataset redistribution rights remain unresolved.

## Remediation status

| Issue | Status | Evidence and remaining limit |
|---|---|---|
| PCOS `PCOS (Y/N)` semantics | Partially corrected | The schema marks the field `target_unvalidated`, allows source values `0` and `1`, and now records that source meaning and criteria are unverified. Comparisons are labelled exploratory and use neutral source-label directions. Local inspection found only in-domain labels, but no canonical source, data dictionary, or classification criteria were established. |
| Thyroid categorical output | Corrected and tested | Schema categories, `MISSING`, and `UNKNOWN` are reported with counts, percentages, and an all-rows denominator. Unknown values are not mapped to known values; the input frame and source file remain unchanged. Thyroid unknowns are warnings requiring recorded acknowledgement. Other invalid schema values remain hard failures. |
| Adenomyosis ingestion through analysis | Corrected and tested on synthetic fixtures | Ambiguous rows fail ingestion; glossary and blank rows are excluded; duplicate serial and clinical-reference numbers are rejected; only eligible rows reach analysis. Tests assert reason codes, no row-value leakage to attempt logs, and unchanged fixture hashes. |
| Adenomyosis categorical output | Corrected and tested | Categorical fields now use frequency summaries rather than numeric coercion. `MISSING` is explicit and percentages use all eligible/all-source rows as stated by the output denominator. |
| Legacy adenomyosis cleaner | Corrected and tested on synthetic fixtures | The cleaner now requires explicit source, output, and missing-report paths; it rejects in-place writes, existing destinations, missing output directories, ambiguous rows, and duplicate identifiers. It checks the source hash before and after writing. The cleaner was not run against any original dataset. |
| Approval/provenance controls | Partially corrected | The synthetic demo records permission as unknown and approval as pending, and does not call the genuine approval or approved-analysis routes. Warning acknowledgement codes are persisted and checked at analysis time. The registry still cannot authenticate a locally supplied approver name or verify a permission reference. |
| Python 3.12 compatibility | Corrected and tested | Full and public-CI suites ran in Python 3.12.16 with the checked 24-package hashed lock. One XLS-fixture test was skipped because the fixture was unavailable. |

## PCOS source and label audit

The local source file is `datasets/PCOS Dataset.csv`; the repository schema is
`pcos-source-v1` in `triora/config/dataset_schemas.json`. The field is an
unvalidated target, not a validated diagnosis. Local aggregate inspection found
no missing or off-domain `PCOS (Y/N)` values, but does not establish what the
source labels mean. No verified source citation, coding criteria, or clinical
validation evidence was located. Group comparisons must remain exploratory.

The analysis now describes the direction as source label `1` minus source label
`0`; it no longer calls either group “control” or “affected”. The synthetic
regression test verifies the exploratory marker and effect direction.

## Thyroid category policy

For each schema-categorical field, the specialized output reports all declared
categories, including zero-count categories, plus `MISSING` and `UNKNOWN`.
Percentages use every input row as the denominator, recorded as
`category_denominator` and `category_denominator_type=all_rows`. Raw unknown
labels are represented only by the `UNKNOWN` bucket in output. The original
values remain in the input and are excluded from category-specific calculations.

Unknown thyroid categories create `unknown_categories` validation warnings.
Approval records the acknowledged warning codes; approval cannot proceed
without acknowledgement, and the analysis gate also rejects warning-bearing
legacy records without acknowledgement metadata. Unknown values in other
schema categories and invalid thyroid target values remain hard failures.

## Protected-file integrity

A before/after SHA-256 comparison covered 168 files under `datasets`,
`research_results`, `visualizations`, `results`, `.triora`, and `data`.
**Zero files were added, missing, or changed.** The new end-to-end and cleaner
tests use temporary synthetic fixtures; the synthetic demonstration wrote only
to a temporary directory. All 168 protected paths are Git-ignored and none are
tracked. The staging area is empty.

## Verification

- Python 3.12.16, hashed lock: **68 passed, 1 skipped**.
- Public-CI selection, `-m "not restricted_data"`: **65 passed, 1 skipped,
  3 deselected**.
- Focused Python 3.12.16 remediation/regression selection: **64 passed,
  1 skipped**.
- Focused Python 3.13.7 remediation/regression selection: **62 passed,
  3 skipped**.
- The skipped test was `tests/test_ingestion.py::test_xls_ingestion_reads_an_existing_nonclinical_workbook`; the XLS fixture was
  unavailable.
- Hashed lock verification found all **24 packages** at their locked versions
  and hashes, with no environment changes required.
- A standalone synthetic run produced all four categories and 18 labelled
  artifacts. Two runs per category had matching source and result hashes;
  the manifest states `clinical_evidence=false`.

No datasets, historical outputs, or publication approvals were modified. No
files were staged; no commit, remote, or push was created.

## Remaining issues

1. Establish the canonical source, semantics, and classification criteria for
   the real PCOS target before interpreting group comparisons beyond
   exploratory software output.
2. Obtain verifiable redistribution permission for each real dataset before
   approval or publication.
3. Configure and verify authorized maintainers, required reviewers, and
   protected GitHub environments; those settings cannot be established from
   repository files.
4. Conduct independent scientific review of the revised behavior. No clinical
   validity or diagnostic accuracy is established by these tests.
