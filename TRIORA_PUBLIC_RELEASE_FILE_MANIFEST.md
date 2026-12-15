# TRIORA Public Release File Manifest

Audit date: 2026-12-14

Scope: every regular file in the repository worktree, including hidden and
nested files, ignored files, local environments, caches, data, and Git
metadata. This manifest classifies publication eligibility; it does not grant
ownership, permission, or a software license.

## Inventory coverage

The inventory contains **30,494 regular files**:

| Path family | Count | Classification |
|---|---:|---|
| `.git/` | 478 | C — private Git metadata |
| `venv/` | 29,737 | C — local Python environment |
| `datasets/` | 45 | C — research data and processed copies |
| `research_results/` | 99 | C — research outputs |
| `results/` | 3 | C — generated outputs |
| `visualizations/` | 21 | C — data-derived artifacts and analysis script |
| `notebooks/` | 12 | C — data-specific exploratory work |
| `.pytest_cache/` | 6 | C — local test cache |
| All `__pycache__/` files | 31 | C — local bytecode |
| All remaining project files | 62 | A, B, or C as enumerated below |

The counts include this manifest and
`TRIORA_FINAL_PRE_PUBLICATION_REPORT.md`. The latter is a release-review
document, not a proposed public project file. Empty directories are not
counted. `.git/`, `venv/`, all caches, and all private data/output families
must not be copied to a public release.

The count table is a point-in-time inventory from before the five final
governance review reports below were created. It is not a live count of the
current worktree; regenerate counts and review all paths before any future
staging.

## A. APPROVED FOR PUBLICATION

These four files are approved for public disclosure based on the current
content and provenance review. This does not make the project code licensed or
approve any B- or C-class file.

- `.gitignore`
- `pytest.ini`
- `requirements.txt`
- `requirements-py312.lock`

## B. REQUIRES EXPLICIT HUMAN CONFIRMATION

Do not include these files in a public release until the maintainer has
reviewed the individual file, confirmed publication authority and content, and
explicitly approved inclusion. Source code and workflow files were AI-assisted;
the sole-human-developer attestation does not replace this file-level review.

### Source, tests, and workflows — 24 files

- `.github/workflows/publish-public-analysis.yml`
- `.github/workflows/research-adenomyosis.yml`
- `.github/workflows/research-endometriosis.yml`
- `.github/workflows/research-pcos.yml`
- `.github/workflows/research-thyroid.yml`
- `scripts/build_comparison_report.py`
- `scripts/run_public_analysis.py`
- `scripts/run_synthetic_demo.py`
- `scripts/validate_public_dataset.py`
- `tests/test_corrective_regression.py`
- `tests/test_ingestion.py`
- `tests/test_schema_catalog.py`
- `tests/test_synthetic_demo.py`
- `triora/__init__.py`
- `triora/__main__.py`
- `triora/analysis.py`
- `triora/cli.py`
- `triora/config/dataset_schemas.json`
- `triora/ingestion.py`
- `triora/registry.py`
- `triora/research_analysis.py`
- `triora/row_classification.py`
- `triora/thyroid.py`
- `triora/version_stability.py`

### Documentation, notices, and non-operative drafts — 20 files

- `CONTRIBUTING.md`
- `README.md`
- `LICENSE.draft`
- `NOTICE.draft`
- `THIRD_PARTY_NOTICES.md`
- `TRIORA_DATA_GOVERNANCE.md`
- `TRIORA_DATASET_LICENSE_AND_PERMISSION_REGISTER.md`
- `TRIORA_DEPENDENCY_LICENSE_AUDIT.md`
- `TRIORA_FINAL_PRE_PUBLICATION_REPORT.md`
- `TRIORA_FINAL_SOURCE_PROVENANCE.md`
- `TRIORA_FIRST_GITHUB_RELEASE_REPORT.md`
- `TRIORA_GITHUB_GOVERNANCE_CHECKLIST.md`
- `TRIORA_LIMITATIONS_AND_RISKS.md`
- `TRIORA_PUBLIC_RELEASE_FILE_MANIFEST.md`
- `TRIORA_REPRODUCIBILITY_GUIDE.md`
- `TRIORA_STATISTICAL_METHODS.md`
- `TRIORA_TECHNICAL_ARCHITECTURE.md`
- `docs/github_actions.md`
- `docs/research_ingestion.md`
- `docs/scientific_limitations.md`

The Apache-2.0 and NOTICE files are drafts only. They are not licenses or
publication approvals. The release-review reports and manifest are internal
working documents and are not part of the conditional initial release
allowlist.

## C. PRIVATE — MUST NOT BE PUBLISHED

This classification applies regardless of Git ignore status.

### Research data and outputs

- Every file under `datasets/` (45 files), including all PCOS, thyroid,
  endometriosis, and adenomyosis source and processed data.
- Every file under `research_results/` (99 files), including row-level
  exports, aggregate results, tables, reports, and images.
- Every file under `results/` (3 files).
- Every file under `visualizations/` (21 files), including
  `visualizations/notebooks/analysis/endometriosis_visualization.py`, which
  reads a restricted dataset and creates data-derived output.
- Every file under `notebooks/` (12 files), including exploratory scripts and
  embedded outputs.

The redistribution and research-use permissions for the four source datasets
are separately unverified. Aggregate outputs are not automatically safe to
publish.

### Legacy and data-inspection scripts

- `04_fix_thyroid.py`
- `Untitled-1.py`
- `Untitled-1.py.before_thyroid_fix.bak`
- `Untitled-2.py`
- `prepare_triora_final_validation.py`
- `inspect_datasets.py/inspect_datasets.py`

These are not on the reviewed release allowlist and may read restricted inputs
or produce source-derived outputs.

### Superseded or internal reports

- `INDEPENDENT_IMPLEMENTATION_AUDIT.md`
- `TRIORA_CORRECTIVE_IMPLEMENTATION_REPORT.md`
- `TRIORA_FINAL_READINESS_ASSESSMENT.md`
- `TRIORA_FINAL_SCIENTIFIC_VALIDATION_REPORT.md`
- `TRIORA_GITHUB_RELEASE_AUDIT.md`
- `TRIORA_GITHUB_RELEASE_RECHECK.md`
- `TRIORA_PUBLICATION_RIGHTS_AND_COMPATIBILITY_REPORT.md`
- `TRIORA_SOURCE_CODE_PROVENANCE_REPORT.md`
- `FINAL_FILE_REVIEW_REGISTER.md`
- `THIRD_PARTY_PROVENANCE_REPORT.md`
- `COPYRIGHT_AND_LICENSE_READINESS.md`
- `GITHUB_GOVERNANCE_VERIFICATION.md`
- `FINAL_PUBLIC_RELEASE_CHECKLIST.md`

These are historical/internal audit records. Some contain local paths,
data-derived details, or conclusions superseded by this review.

### Local internals

- Every file under `.git/` (478 files).
- Every file under `venv/` (29,737 files).
- Every file under `.pytest_cache/` (6 files).
- Every file under any `__pycache__/` directory (31 files).
- Any present or future local database, registry, credential, secret, private
  key, temporary output, or restricted-data path.

## Rights, content, and release gates

- The maintainer attested to independent development, sole human source-code
  authorship, no institutional/employer project, and AI coding assistance.
  File-level review of the 24 proposed AI-assisted code, test, and workflow
  files remains outstanding. The source scan found no explicit copied-code
  notices, but no source-to-source similarity analysis was performed.
- No effective `LICENSE` or `NOTICE` exists. Apache-2.0 is a preferred draft,
  not an active license. The legal copyright-holder name and final source
  review are unresolved.
- Dataset research-use and redistribution permissions remain unverified; all
  source datasets and derived outputs stay private.
- Dependency license evidence is recorded in
  `TRIORA_DEPENDENCY_LICENSE_AUDIT.md`. Dependencies are not vendored, and
  their licenses do not license TRIORA.
- Python 3.12.16 tests passed: **52 passed, 1 skipped** for the full suite;
  **49 passed, 1 skipped, 3 deselected** for the public-CI selection.
- No GitHub remote exists. Branch protection, required reviews, repository
  Actions permissions, environment protections, and secret-protection
  settings are unverified in GitHub.
