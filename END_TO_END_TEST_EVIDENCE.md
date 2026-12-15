# End-to-End Test Evidence

## Environment and lock

- Interpreter: **CPython 3.12.16**, isolated under the system temporary
  directory.
- Lock: `requirements-py312.lock`, installed with hash checking.
- Packages: **24 resolved and checked**; `pytest==8.3.5`,
  `numpy==2.2.3`, `pandas==2.2.3`, `scipy==1.15.2`, and
  `statsmodels==0.14.4`.
- `uv pip sync --offline --require-hashes --check requirements-py312.lock`
  reported that the environment was up to date and would make no changes.

## Test results

| Command | Result |
|---|---|
| `python -m pytest -q -rs` using Python 3.12.16 | 68 passed, 1 skipped |
| `python -m pytest -q -rs -m "not restricted_data"` using Python 3.12.16 | 65 passed, 1 skipped, 3 deselected |
| Focused remediation, ingestion, corrective-regression, and demo tests using Python 3.12.16 | 64 passed, 1 skipped |
| Same focused selection using Python 3.13.7 | 62 passed, 3 skipped |

The only skip in the Python 3.12 suite was
`tests/test_ingestion.py::test_xls_ingestion_reads_an_existing_nonclinical_workbook`:
the XLS fixture was not available. The public-CI command matches the workflow
marker selection.

## Focused evidence

`tests/test_scientific_remediation.py` covers:

- Thyroid known, unknown, missing, and zero-count allowed categories.
- All-row percentage denominators and unchanged input values.
- Hard failure for invalid non-thyroid categories.
- Warning acknowledgement required at approval, acknowledgement-code
  persistence, and analysis blocking when acknowledgement is absent.
- Migration of older registry records without acknowledgement metadata.
- Neutral, exploratory PCOS source-label comparisons.
- Adenomyosis accepted-row analysis, glossary/blank-row exclusion, ambiguity
  rejection, serial/CR duplicate rejection, reason-code logging, and unchanged
  synthetic source hashes.
- Legacy cleaner refusal of ambiguous/duplicate inputs, in-place or overwrite
  writes, and automatic output-directory creation.
- Synthetic demonstration exclusion from the genuine approval routes.

The existing corrective regression and ingestion suites were included in the
focused selection.

## Synthetic demonstration

The standalone run generated all four research categories and 18
`SYNTHETIC_ONLY_` artifacts in a temporary directory. The manifest reported:

- `clinical_evidence=false`.
- `approval_status=not_approved_synthetic_only`.
- `permission_status=not_applicable_generated_fixture`.
- Repeated-run result hashes matched for each category.

The output does not invoke `DatasetRegistry.approve_dataset` or
`run_approved_analysis`; tests fail if either route is called.

## Source and historical-output integrity

A SHA-256 baseline taken before test execution covered 168 files under
`datasets`, `research_results`, `visualizations`, `results`, `.triora`, and
`data`. The post-test comparison found **zero changed, missing, or added
files**. The adenomyosis cleaner and new end-to-end tests operated only on
temporary synthetic CSVs. All 168 protected paths are Git-ignored and none are
tracked or staged. The real legacy cleaner was not run.

No files were staged, no commits were made, no remote was created, and nothing
was pushed.
