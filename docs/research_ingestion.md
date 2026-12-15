# Controlled research-data ingestion

TRIORA ingestion validates a dataset version and records its provenance locally. It
does not edit source files, merge datasets, create patient-level exports, train
models, or establish clinical validity. Validation acceptance is not research
approval: every version remains pending until a named reviewer approves it.

## Local environment

Use an isolated Python 3.12 environment and install the hash-locked
dependencies:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --require-hashes -r requirements-py312.lock
```

The tests use only clearly marked `TEST-ONLY` synthetic values. They are software
fixtures, not patient observations and not research data.

## Ingest a dataset

Supported input formats are CSV, XLSX, and XLS. Select a schema version from
`triora/config/dataset_schemas.json`. For workbooks with multiple sheets, provide
`--sheet-name`. Use an absolute source path located in an appropriately protected
environment for controlled data. The registry stores the resolved source path and
SHA-256 hash locally, so the registry itself must not be shared with unauthorized
users.

```powershell
python -m triora ingest `
  --dataset-id study-a `
  --category pcos `
  --source-path "C:\protected\study-a.csv" `
  --source "Citation or documented source" `
  --version 1.0 `
  --acquired-date 2026-01-10 `
  --permission-status verified `
  --permission-reference "Institutional approval reference" `
  --access-scope controlled `
  --schema-version pcos-source-v1
```

The ingest command prints only aggregate validation status and reason codes. A
rejection is recorded with its attempt ID and safe reason codes; never copy raw
rows, identifiers, credentials, or unrestricted source paths into issue reports.
Every registered version includes provenance, schema version, source hash, row
count if supplied, permission status, validation status, and approval status.

Useful registry commands:

```powershell
python -m triora datasets
python -m triora attempts --limit 50
```

## Approve and analyze

Review the data source, permission evidence, schema differences, missingness,
duplicate summaries, identifier/leakage warnings, and validation status before
approval. Permission verification and analysis approval are separate decisions.
Warnings require explicit acknowledgement:

```powershell
python -m triora approve `
  --dataset-id study-a `
  --version 1.0 `
  --approver "Reviewer name" `
  --reason "Documented review decision" `
  --acknowledge-warnings
python -m triora run --dataset-id study-a --version 1.0
```

The analysis command rechecks the source hash and schema, then writes only aggregate
descriptive results under `research_results/ingestion_runs/`. Identifiers,
unvalidated targets, and possible leakage variables are excluded from statistical
summaries. Numeric summaries are limited to schema-declared continuous/count
variables; categorical and ordinal variables are tabulated as frequencies. No
diagnostic modelling or cross-dataset pooling is performed. Outputs and the local
registry are git-ignored; do not attach them to public issues or pull requests.

This approved route uses the shared schema-driven aggregate analyzer for the four
categories. Existing notebooks and fixed-path scripts remain unchanged and are not
invoked by ingestion or CI: some read patient-level inputs directly, use
unvalidated labels, or emit detailed records/plots. Connecting one of those scripts
requires a separate review and an adapter that preserves the approval, privacy,
and target safeguards.

## Public inputs and GitHub Actions

GitHub Actions runs code/schema tests and may validate explicitly public inputs
under `datasets/public-permitted/<category>/<dataset-id>/<version>/`. This path is an
opt-in exception to the dataset ignore rule. Only commit source files whose
redistribution permission has been independently verified and documented. Never
put controlled, restricted, identifiable, or permission-uncertain data in this
directory or any GitHub repository.

Each version directory must contain one source file and `metadata.json` with:

```json
{
  "dataset_id": "public-study",
  "source": "Citation or source URL",
  "version": "1.0",
  "acquired_date": "2026-01-10",
  "permission_status": "verified",
  "permission_reference": "License or permission record",
  "schema_version": "pcos-source-v1",
  "source_file": "source.csv",
  "expected_rows": 100
}
```

Automatic CI checks the public input against its declared schema and permission
metadata but does not approve it, run research analysis, or upload datasets or
research outputs. Inputs with identifier columns are rejected from public scope.

An authorized maintainer may manually dispatch
`.github/workflows/publish-public-analysis.yml` for a verified public input. The
run requires a category, dataset ID/version, a non-empty approval rationale, and
explicit warning acknowledgement when validation raises warnings. Before enabling
this workflow, configure the GitHub `research-analysis` environment with required
reviewers. Only the aggregate report, quality JSON, statistical CSV, and
reproducibility JSON are retained as a 14-day Actions artifact; the registry and
source dataset are not attached. This is a manual, explicitly approved action, not
automatic publication or release. Actions use read-only repository permissions
and must never receive secrets for dataset access.

The existing PCOS and adenomyosis source schemas require identifier columns, so
they intentionally fail the public-scope gate as-is. Do not remove columns from
source files to work around that gate; add and review a deidentified schema
version that represents the exact public input structure before using those
categories in GitHub Actions.

## Reproduce results and report issues

Run `python -m pytest -q` from the repository root. To independently reproduce a
result, retain the exact dataset version in its authorized environment, verify its
SHA-256 against the local registry, confirm the schema version, and invoke the
approved run command. Record Python and pandas versions from
`reproducibility.json`; run IDs and execution timestamps vary, while aggregate
statistics are derived deterministically from the unchanged input.

For errors, file an issue with the command, software versions, attempt/run ID, and
redacted reason code. Do not attach patient data, database files, unrestricted
paths, or secrets. Submit code and schema improvements through a pull request with
tests. Changes to a schema should include the source citation, column definitions,
units, allowed values, and rationale; do not silently repurpose an existing schema
version.
