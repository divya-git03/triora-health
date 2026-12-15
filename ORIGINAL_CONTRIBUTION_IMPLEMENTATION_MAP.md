# TRIORA Original Contribution Implementation Map

Assessment date: 2026-12-14

## Scope and evidence

This is a read-only implementation review of the five design contributions
identified in `ORIGINAL_CONTRIBUTION_REGISTER.md`. It follows current source
and test paths, executes selected tests, and distinguishes feature behavior
from authorship, permission verification, and clinical validation.

The attached legacy cleaner, `notebooks/analysis/adenomyosis_cleaning.py`,
was inspected but not executed. No dataset, historical output, approval,
commit, or remote was changed.

## Verification run

Focused tests were run using Python 3.13.7:

- 14 selected tests covering four-category schema, ingestion/approval,
  redacted rejection logs, source-hash enforcement, synthetic and actual
  adenomyosis row classification, PCOS/thyroid/endometriosis adapters, and
  the synthetic demonstration: **14 passed**.
- Two actual-thyroid-source tests, with generated files confined to pytest
  temporary directories: **2 passed**.
- Combined result: **16 passed, 0 skipped**.

The actual adenomyosis classification test hashes the local source before and
after reading it and asserts the hash is unchanged. The thyroid tests read the
source and write only to pytest temporary paths. Synthetic tests and the
additional runtime probes used generated frames. This was not a full-suite or
Python 3.12 run.

## Contribution 1 — Separation of the four research areas

**Status: Implemented and tested for category routing; only partially
independent as an architecture.**

### Execution path

1. `triora/config/dataset_schemas.json` defines schemas under `pcos`,
   `thyroid`, `endometriosis`, and `adenomyosis`.
2. `triora/cli.py` restricts `--category` to those four values and builds an
   `IngestionRequest`.
3. `triora/ingestion.py::ingest_dataset` resolves the category/schema and
   calls `validate_frame`.
4. `triora/registry.py::DatasetRegistry` stores each dataset/version with its
   category.
5. `triora/analysis.py::run_approved_analysis` routes by the stored category.
   The route table currently maps all four values to the same
   `_aggregate_statistics` function, then calls
   `triora/research_analysis.py::build_research_analysis` for the
   condition-specific routine.
6. Results are written to a single-category run directory:
   `<output_root>/<category>/<dataset_id>/<version>/<run_id>/`.

### Inputs and outputs

Input is one registered dataset version and one declared category/schema.
There is no code path in this workflow that pools patient rows across the
four categories. The analysis run writes aggregate result CSV, quality JSON,
reproducibility JSON, and a report. Registry run metadata records the category
as the pipeline.

### Validation and rejection

Unknown categories/schema versions, schema defects, invalid values, failed
validation, unapproved access scope, source hash changes, and missing routes
are rejected by ingestion or analysis gates. The workflow tests also inspect
category-specific public-data checkout paths, but those workflow tests were
not part of this focused run.

### Tests and direct evidence

- `tests/test_ingestion.py::test_schema_catalog_covers_four_categories`
- `tests/test_synthetic_demo.py::test_synthetic_demo_covers_all_categories_and_repeats_results`
- Source inspection of `cli.py`, the schema catalog, `analysis.py`, and
  `research_analysis.py`

The two named tests passed in this run.

### Incomplete or non-independent behavior

This is one shared registry and execution engine, not four separate
applications or fully independent pipelines. The explicit `routes` mapping
initially selects the same generic function for every category; the specialized
`build_research_analysis` result replaces the generic result when nonempty.
The demonstration proves category routing and software execution, not
scientific compatibility or equivalence with every legacy research script.

## Contribution 2 — Data provenance and traceability

**Status: Implemented and tested for recording hashes/metadata and detecting
source changes; permission evidence itself is not verified.**

### Execution path

1. The caller supplies an `IngestionRequest` containing dataset ID, category,
   source path/citation, version, acquired date, permission status/reference,
   access scope, schema version, and optional row/sheet metadata.
2. `triora/ingestion.py::ingest_dataset` validates request fields, computes a
   SHA-256, reads the source, validates its schema/data quality, then compares
   the source hash again.
3. On success, it records a dataset version with
   `DatasetRegistry.register_dataset` and an ingestion attempt with
   `record_attempt`. On failure it records safe reason codes and raises
   `IngestionError`.
4. `run_approved_analysis` retrieves the registered record,
   `::_read_approved_input` rechecks the hash before and after reading and
   validation, then writes aggregate artifacts and records success/failure
   with `DatasetRegistry.record_run`.
5. Reproducibility metadata includes the source hash, category/version,
   schema version, run ID, Python version, and pandas version.

The local SQLite registry stores provenance and approval metadata, not
patient-level rows. It includes a resolved local `source_path`; the database
must therefore remain protected and must not be shared as if it were a
public-only provenance record.

### Tests and direct evidence

- `tests/test_ingestion.py::test_approval_gates_aggregate_outputs_and_source_is_immutable`
- `tests/test_ingestion.py::test_rejected_input_logs_reason_without_record_values`
- `tests/test_ingestion.py::test_source_hash_change_blocks_analysis_and_records_failed_run`

All three passed. These tests use temporary inputs/registries and establish
source-byte preservation, rejection reason logging without fixture row
values, and analysis rejection after a hash mismatch.

### Incomplete or simulated functionality

- `permission_status="verified"` is a caller-provided string. The code checks
  that status, but does not inspect a license, consent form, external
  authorization system, or the contents of `permission_reference`.
- A SHA-256 establishes byte identity relative to a recorded value; it does
  not establish source authenticity, chain of custody, or permission.
- The SQLite registry is mutable local storage, not a signed or tamper-proof
  audit ledger.
- Source paths and metadata may be sensitive. The registry is explicitly
  local; no registry file should be published.

Thus, provenance metadata and integrity checks are implemented, while
independent rights verification and tamper-proof provenance are not
established.

## Contribution 3 — Explicit human approval

**Status: Partially implemented.**

### Execution path

1. Successful ingestion stores `approval_status="pending"`.
2. The CLI `approve` command requires `--dataset-id`, `--version`,
   `--approver`, and `--reason`; optional warnings require explicit
   acknowledgement.
3. `DatasetRegistry.approve_dataset` refuses missing versions, repeated
   approval, unverified permission status, invalid access scope, failed
   validation, unacknowledged warnings, and empty approver/reason fields.
4. `run_approved_analysis` independently checks permission status,
   `approval_status == "approved"`, validation status, and access scope before
   reading the source for analysis.

### Tests and direct evidence

- `tests/test_ingestion.py::test_approval_gates_aggregate_outputs_and_source_is_immutable`
- `tests/test_ingestion.py::test_source_hash_change_blocks_analysis_and_records_failed_run`

Both passed. The first proves that an unapproved version is blocked and that
the recorded approval permits the test run.

### Incomplete or simulated functionality

The system records a non-empty approver name and rationale, but does not
authenticate the person, enforce roles, require a second account, or verify
that the approver is authorized. Anyone with access to the registry and
application can provide those strings through the CLI/API.

The synthetic demo calls `registry.approve_dataset` itself with the fixed
approver label `"TRIORA synthetic demonstration"`. That is appropriate for
testing synthetic fixtures but is not a human approval and must not be
presented as proof of the production review process.

Accordingly, an explicit approval *record and execution gate* exist; verified
human identity/authority do not.

## Contribution 4 — Rejection of ambiguous adenomyosis records

**Status: Implemented at classification/validation level, but insufficiently
tested end-to-end.**

### Execution path and rules

1. `triora/ingestion.py::validate_frame` invokes
   `classify_adenomyosis_rows` for the adenomyosis category.
2. `triora/row_classification.py::classify_adenomyosis_rows` copies and
   normalizes column names, then classifies each row:
   - Blank: no nonblank cells.
   - Patient-like: serial, CR number, and age parse numerically; serial is a
     positive integer; age is nonnegative; at least 20 cells are nonblank.
   - Glossary: serial, CR number, and age are absent; exactly one cell is
     nonblank; the `hypothyroidism` column exists.
   - Otherwise: ambiguous.
3. Duplicate serial rows are counted and excluded from the returned eligible
   frame.
4. `validate_frame` returns a failure for ambiguous rows or duplicate serials.
5. `analysis.py::_read_approved_input` repeats classification after
   validation, rejects any ambiguous rows and any duplicate serials, and only
   returns the eligible frame for analysis.
6. `research_analysis.py::build_research_analysis` also classifies its
   adenomyosis input and fails on ambiguity before producing descriptive
   results.

The code calls records **patient-like**, not verified patients. On the
existing local source, the test expects 30 patient-like rows, 18 glossary
rows, 3 blank rows, 0 ambiguous rows, and 30 eligible rows.

### Tests and direct evidence

- `tests/test_corrective_regression.py::test_synthetic_adenomyosis_row_classification_counts`
- `tests/test_corrective_regression.py::test_actual_adenomyosis_source_classification_counts`
- `tests/test_corrective_regression.py::test_adenomyosis_ambiguous_and_duplicate_serials_fail_closed`
- `tests/test_corrective_regression.py::test_adenomyosis_glossary_and_blank_rows_never_enter_eligible_frame`

All four passed. The actual-source test checks the source hash before and
after reading it. These tests demonstrate classification behavior, including
the local 30/18/3 counts, but do not exercise a complete ingest → approval
attempt → analysis rejection for an ambiguous source.

### Incomplete or risky behavior

- The glossary predicate checks that a `hypothyroidism` column exists, but
  does not check that the single nonblank cell is in that column. A lone value
  in another column could be categorized as glossary.
- CR number is required to parse as numeric but is not required to be
  positive or integral.
- The patient-like rule is a structural heuristic, not evidence that a row
  represents a person or a clinically valid observation.
- The attached legacy cleaner is not part of this gated route. It selects
  rows solely by nonmissing `"serial no."`, drops identifier columns, and
  writes directly to `datasets/processed/adenomyosis_clean.csv` and a
  missingness report. It neither applies the current ambiguous-row rule nor
  protects an existing output from overwrite. It was inspected, not run.

## Contribution 5 — Synthetic demonstrations kept separate from clinical evidence

**Status: Implemented and tested for the demonstration path.**

### Execution path

1. `scripts/run_synthetic_demo.py::_synthetic_frame` constructs artificial
   rows from the schema roles and marks generated identifiers/categories as
   synthetic.
2. `_run_category` writes the synthetic source CSV and SQLite registry under
   a `TemporaryDirectory`, computes a source hash, ingests the input, approves
   the synthetic version, and calls the same `run_approved_analysis` route.
3. `run_synthetic_demo` executes two independent runs for each of the four
   categories and compares the generated source hash, validation report, and
   `statistical_results.csv` hash.
4. It copies result, quality, reproducibility, and report files to the
   caller's output directory with `SYNTHETIC_ONLY_` names. It writes a
   provenance manifest with `clinical_evidence: false` and a labelled README.
5. A nonempty output directory raises `FileExistsError`; tests verify an
   existing marker file is preserved.

### Tests and direct evidence

- `tests/test_synthetic_demo.py::test_synthetic_demo_covers_all_categories_and_repeats_results`
- `tests/test_synthetic_demo.py::test_synthetic_demo_does_not_overwrite_existing_output`

Both passed. The first runs all four categories through ingestion, approval,
and analysis twice, then checks the labels and repeated result hashes.

### Incomplete or simulated functionality

- The demo automatically approves its own synthetic input; it tests the
  analysis gate but does not demonstrate human review.
- Its generated values are simple schema-shaped fixtures, not realistic
  distributions, representative samples, or clinical observations.
- Reproducibility comparison covers generated source hashes, validation
  reports, and statistical-result CSVs. It does not assert byte equality of
  every artifact; run IDs and execution timestamps intentionally differ.
- This demonstration establishes software-path execution only, not the
  scientific validity of methods or any clinical conclusion.

## Demonstrable to an independent reviewer now

An independent reviewer can reproduce the category schema/routing and
synthetic-only workflow; verify the approval gate using temporary test data;
verify source-hash rejection and source-byte preservation; inspect the
adenomyosis classifier's unit tests and actual-source 30/18/3 result; and
observe the explicit limits of the current analysis adapters.

The reviewer cannot infer verified human identity, dataset redistribution
rights, clinical validity, authorship of the implementing code, or full
legacy-pipeline equivalence from these behaviors.
