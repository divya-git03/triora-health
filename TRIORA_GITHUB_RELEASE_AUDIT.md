# TRIORA GitHub Release Audit

Audit date: 2026-12-13

Scope: final pre-first-push security, data-governance and reproducibility audit.
No source dataset or historical output was modified. No file was staged. No
commit, push, release or GitHub upload was performed.

## Final decision

# NOT APPROVED — ISSUES REMAIN

The repository may not be safely pushed as-is because it has no remote or commit
yet, most project files are untracked, source datasets and row-level outputs are
not broadly excluded from a first-push mistake, redistribution permissions have
not been established, and the `.gitignore` is incomplete for `research_results`,
`results`, `visualizations` and registry/output directories.

The documented Actions controls and test suite are favorable, but they do not
resolve the repository's restricted-data or permission status.

## Repository state

Verified:

- Branch: `master`
- Status: unborn repository branch with no commits
- Staged files: none
- Remotes: none configured
- Existing repository files: untracked
- No `git ls-files` results exist

No remote, branch, visibility or tracking state was changed.

## Test and reproducibility evidence

Clean environment installed from `requirements.txt`:

- 28 tests passed.
- 1 test skipped.
- Python modules compiled successfully.

The skipped test is an XLS fixture dependency/availability case. CSV, XLSX,
approval, hash, registry, schema and aggregate tests passed. The clean suite
did not prove clinical validity.

Before and after the clean test run, SHA-256 hashes were compared across
existing dataset, output, notebook and result folders. Changed file count: zero.
Missing file count: zero.

Observed source and governance files remain unchanged.

## GitHub Actions security

All five workflows use least-privilege `contents: read`.

Immutable references verified through GitHub tag refs:

| Action | Human reference | Commit SHA |
|---|---|---|
| `actions/checkout` | v4 | `11d5960a326750d5838078e36cf38b85af677262` |
| `actions/setup-python` | v5 | `a26af69be951a213d495a4c3e4e4022e16d87065` |
| `actions/upload-artifact` | v4 | `ea165f8d65b6e75b540449e92b4886f43607fa02` |

Human-readable comments are retained.

Pull-request workflows execute only repository code and public-permitted input
paths with read-only repository permissions. They do not declare restricted
credentials or restricted datasets.

The manual workflow:

- Uses `workflow_dispatch`.
- Uses `environment: research-analysis`.
- Uploads one approved run directory with aggregate files.
- Retains artifacts for 14 days.
- Has no source dataset or SQLite registry in the explicit artifact allowlist.

GitHub environment required-reviewer settings must be verified in the GitHub
repository UI; repository files cannot prove that configuration.

## Secret and identifier scan

Repository text was scanned for:

- GitHub tokens.
- AWS-style access keys.
- PEM private-key markers.
- Password/secret/client-secret assignments.

Suspicious credential-pattern matches: zero.

This is a pattern scan, not proof that no credential or identifier exists.
No `.env` or key/certificate file was found outside ignored environment caches.

## Dataset and disclosure findings

Existing source data and derived row-level files include:

- PCOS patient/file identifiers and health measurements.
- Thyroid record-like values and diagnoses/comments.
- 5000 endometriosis observations.
- Adenomyosis serial, clinical-reference and clinical fields.
- A 624990-byte thyroid source ZIP containing 40 archive entries.

No redistribution permission, consent documentation, ethics authorization,
de-identification attestation or public license was found.

The final software files contain direct or generated identifiers:

| File | Identifier header found |
|---|---|
| PCOS software input | `patient_id` |
| Thyroid software input | `record_id` |
| Endometriosis software input | `record_id` |
| Adenomyosis software input | `record_id` |

The generated identifiers must not be treated as source-level authentication
or de-identification.

## Synthetic test data

Test fixtures are marked `TEST-ONLY` or use synthetic frames. One test uses an
installed non-clinical XLS package fixture only as a format check. Tests do not
present synthetic values as patient observations.

## Clinical documentation review

The reports distinguish exploratory results and unresolved limitations. No
supported diagnostic-accuracy or clinical-validation claim was found in the
reviewed report text.

The repository should not be described as clinically validated, even when a
repository file is pushed.

## A. SAFE TO PUSH

The following categories are code-only or test-only candidates, subject to normal
code review and no accidentally staged restricted files:

- `triora/__init__.py`
- `triora/__main__.py`
- `triora/analysis.py`
- `triora/cli.py`
- `triora/ingestion.py`
- `triora/registry.py`
- `triora/research_analysis.py`
- `triora/row_classification.py`
- `triora/thyroid.py`
- `triora/version_stability.py`
- `triora/config/dataset_schemas.json`
- `scripts/validate_public_dataset.py`
- `scripts/run_public_analysis.py`
- `scripts/build_comparison_report.py`
- `tests/test_ingestion.py`
- `tests/test_schema_catalog.py`
- `tests/test_corrective_regression.py`
- `requirements.txt`
- `.github/workflows/research-pcos.yml`
- `.github/workflows/research-thyroid.yml`
- `.github/workflows/research-endometriosis.yml`
- `.github/workflows/research-adenomyosis.yml`
- `.github/workflows/publish-public-analysis.yml`
- `.gitignore`

Even these files require the Git staging command to be reviewed before push.

## B. REQUIRES HUMAN REVIEW

The following require data-owner, scientific, privacy or legal review before
consideration for publication:

- `TRIORA_*` reports and readiness/audit documents.
- `INDEPENDENT_IMPLEMENTATION_AUDIT.md`
- `docs/research_ingestion.md`
- `research_results/final/PUBLICATION_READINESS_REPORT.md`
- `research_results/final/TRIORA_research_report.md`
- `research_results/final/TRIORA_dataset_dictionary.csv`
- `research_results/final/TRIORA_validation_summary.csv`
- `research_results/final/TRIORA_software_input_metadata.json`
- `research_results/TRIORA_pipeline_comparison.csv`
- `research_results/TRIORA_pipeline_comparison.json`
- Four final `*_statistical_results.csv` files.
- Four final `*_data_quality_report.csv` files.
- Existing aggregate or distribution CSV files under `research_results/`,
  `results/` and `visualizations/`.
- Existing visualization PNG and aggregate image outputs.
- Legacy notebooks and original analysis scripts.
- `Untitled-*.py` and `.bak` scripts.
- `prepare_triora_final_validation.py`.
- Any file containing absolute Windows paths or source hashes.
- Public-permitted dataset directories, if added later.
- GitHub environment and branch protection settings.

No human review evidence was found for redistribution permission or de-
identification.

## C. MUST NOT BE PUSHED

The following must remain private or outside a first GitHub push:

- `datasets/PCOS Dataset.csv`
- `datasets/endometriosis_data.csv`
- `datasets/adenomyosis data file 1.csv`
- `datasets/thyroid+disease.zip`
- `datasets/thyroid/**/*`
- `datasets/processed/**/*`
- `research_results/thyroid0387_corrected.csv`
- `research_results/Thyroid_cleaned_named_columns.csv`
- `research_results/Adenomyosis_duplicate_rows_to_review.csv`
- Every final `*_research_dataset.csv`.
- Every final `*_software_input.csv`.
- Every row-like thyroid, PCOS, endometriosis or adenomyosis output.
- `visualizations/thyroid/thyroid0387_inspected.csv`.
- `visualizations/thyroid/thyroid_invalid_age_records.csv`.
- Other CSVs or scripts that expose patient-like or source-derived records.
- `venv/` and `.venv/`.
- `.git/`, `.triora/`, `.pytest_cache/`, `__pycache__/`.
- Registry SQLite files, source copies and ingestion-run directories.
- `.env`, `.env.*`, private keys, credentials and secret stores.

No such `.env`, key or registry file was found at audit time. The classification
is still mandatory if one is introduced.

## .gitignore completeness

Current strengths:

- Ignores `venv/`, `.venv/`, caches and `.env*`.
- Ignores `datasets/*`, with an explicit public-permitted opt-in.
- Ignores ingestion registry and ingestion-run output directories.
- Ignores selected thyroid corrected and adenomyosis duplicate exports.

Unresolved gaps:

- `research_results/` is not broadly ignored.
- `visualizations/` is not broadly ignored.
- `results/` is not ignored.
- Generated notebooks and arbitrary CSV exports are not broadly governed.
- `.git/` is handled automatically, not by repository policy.

Consequently, the first push could accidentally stage restricted outputs unless
the data-owner selects only reviewed code paths.

## Restricted-data CI and artifact controls

The workflows do not currently declare restricted-data mounts or secrets.
The manual workflow explicitly checks public-permitted input and identifier
status, then uploads aggregate output only.

Residual risks:

- Untrusted pull-request code still runs in a public-runner process; it has no
  restricted credentials by workflow declarations, but repository secrets are
  not available to fork pull requests unless repository settings change.
- Aggregate outputs can contain small group counts and require disclosure
  review.
- Environment required reviewers are not verifiable from files alone.
- Source permissions are not documented.

## Required human actions before controlled push

1. Obtain written redistribution permission or license clearance for every
   source dataset.
2. Obtain privacy/de-identification confirmation for any patient-like data.
3. Confirm GitHub environment required reviewers and branch protections.
4. Update ignore rules to cover all row-level/derived result directories.
5. Review and reduce absolute local paths in documentation.
6. Decide whether aggregate statistical reports may be public.
7. Select a small reviewed allowlist of code, tests, schemas and workflows.
8. Create a first commit only after the staged diff is independently inspected.

## Final evidence statement

Evidence supports the following:

- Code and tests are materially implemented and tested.
- Source and generated-output hashes did not change during tests.
- No credential-pattern match was found.
- GitHub third-party action references were verified as immutable commit SHAs.
- No staged files or remote exists.
- Restricted source permissions and patient-like records remain unresolved.
- The repository's ignore policy does not currently prevent broad generated
  research artifacts from entering an accidental first push.

Therefore: **NOT APPROVED — ISSUES REMAIN**.
