# TRIORA Publication Rights and Compatibility Report

Audit date: 2026-12-14

## Decision

# NOT READY — EXPLAIN REMAINING BLOCKERS

Python 3.12 compatibility is verified locally for the tested dependency
resolution. That technical result does not resolve publication rights.
No TRIORA `LICENSE` was created. Do not make the repository public or stage
the source-code release set until human ownership and publication authority
are documented.

## A. Publication rights sufficiently established

**None of the proposed TRIORA repository files is placed in A on the evidence
available.** The previous file manifest's content-safety A designation means
that a file was suitable for public disclosure from a data-sensitivity
perspective; it is not legal clearance or proof of ownership. The local
session record of Copilot-assisted edits is not a license or rights assignment.

## B. Human confirmation required

These are the proposed public candidates from the content-safety manifest.
They must not be staged or published until an authorized maintainer confirms
the relevant authorship, contributor, employer/funder, and publication rights.

### Documentation and configuration candidates

- `.gitignore`
- `CONTRIBUTING.md`
- `README.md`
- `pytest.ini`
- `requirements.txt`
- `TRIORA_DATASET_LICENSE_AND_PERMISSION_REGISTER.md`
- `TRIORA_DATA_GOVERNANCE.md`
- `TRIORA_LIMITATIONS_AND_RISKS.md`
- `TRIORA_REPRODUCIBILITY_GUIDE.md`
- `TRIORA_PUBLIC_RELEASE_FILE_MANIFEST.md`
- `TRIORA_FIRST_GITHUB_RELEASE_REPORT.md`
- `TRIORA_SOURCE_CODE_PROVENANCE_REPORT.md`
- `TRIORA_DEPENDENCY_LICENSE_AUDIT.md`
- `TRIORA_GITHUB_GOVERNANCE_CHECKLIST.md`
- `TRIORA_PUBLICATION_RIGHTS_AND_COMPATIBILITY_REPORT.md`
- `docs/github_actions.md`
- `docs/scientific_limitations.md`

### Software, tests, schemas, and workflows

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
- `visualizations/notebooks/analysis/endometriosis_visualization.py`

### Other reports that are not on a minimal initial-release allowlist

If any of these are proposed for publication, they also need a separate
authorship, local-path, scientific-content, and disclosure review:

- `INDEPENDENT_IMPLEMENTATION_AUDIT.md`
- `TRIORA_CORRECTIVE_IMPLEMENTATION_REPORT.md`
- `TRIORA_FINAL_READINESS_ASSESSMENT.md`
- `TRIORA_FINAL_SCIENTIFIC_VALIDATION_REPORT.md`
- `TRIORA_GITHUB_RELEASE_AUDIT.md`
- `TRIORA_GITHUB_RELEASE_RECHECK.md`
- `TRIORA_STATISTICAL_METHODS.md`
- `TRIORA_TECHNICAL_ARCHITECTURE.md`
- `docs/research_ingestion.md`

## C. Must remain private or be removed from the proposed release

- Every file under `datasets/` (45 files), including PCOS, thyroid,
  endometriosis, adenomyosis, archives, and processed copies.
- Every file under `research_results/` (99 files) and `results/` (3 files),
  including row-level files, reports, tables, and generated outputs.
- Generated visualization artifacts under `visualizations/`; only the one
  source file listed in B is a separate review candidate.
- All files under `notebooks/` (12 files), including embedded data and outputs.
- Legacy/data-inspection scripts `04_fix_thyroid.py`, `Untitled-1.py`,
  `Untitled-1.py.before_thyroid_fix.bak`, `Untitled-2.py`,
  `prepare_triora_final_validation.py`, and
  `inspect_datasets.py/inspect_datasets.py`.
- Every file under `.git/`, `venv/`, `__pycache__/`, `.pytest_cache/`, and any
  `.triora/` registry, database, local run, credential, secret, or private key.

The categories and path-level exclusions are detailed in
`TRIORA_PUBLIC_RELEASE_FILE_MANIFEST.md`. Ignoring a file in Git does not
change its classification.

## Dataset permission status

For PCOS, thyroid, endometriosis, and adenomyosis, both **permission to use
the dataset for research** and **permission to redistribute it publicly**
remain unverified. These are separate questions. All four source datasets and
their derived row-level data remain private. See the updated
`TRIORA_DATASET_LICENSE_AND_PERMISSION_REGISTER.md`.

## Dependency license review

The tested environment resolved 24 distributions (9 direct and 15
transitive). Package metadata and bundled wheel license files were examined.
Several provide exact SPDX license expressions; others provide legacy labels
or custom/multiple component license files. See
`TRIORA_DEPENDENCY_LICENSE_AUDIT.md` for versions, evidence, and obligations.
Transitive dependencies are not locked, so the audit is tied to this
resolution. Dependency licenses do not license TRIORA itself.

## Python 3.12 compatibility

Python **3.12.16** was available locally through `uv`; a temporary isolated
environment was created from the pinned `requirements.txt`.

- Full local suite: **45 passed, 1 skipped**.
- Public-CI selection (`pytest -m "not restricted_data"`):
  **42 passed, 1 skipped, 3 deselected**.
- The skipped test requires a nonclinical XLS macrodata fixture that was not
  present in the installed `statsmodels` package.
- No GitHub Actions run was possible because no remote or GitHub repository
  exists. Local success verifies this environment only, not all future
  transitive resolutions or GitHub-hosted runner behavior.

## Can documentation and the synthetic demonstration be released separately?

**Technically and from the reviewed data-safety perspective, a documentation-
only release can be separated from the research datasets and analysis package.**
The synthetic demonstration generates clearly labelled synthetic fixtures and
does not read the four local datasets. However, the documentation's human
authorship/publication authority is not established by repository evidence,
so even that documentation-only release still needs maintainer confirmation.

The executable synthetic demo is **not independent of the unresolved source
files**: it imports TRIORA package code and its tests/workflows depend on that
package. Its synthetic-only behavior does not resolve ownership of the
generator or its dependencies. Therefore the documentation and demo may be
separated technically, but neither is approved for publication until the
relevant rights are confirmed. Do not represent generated synthetic results
as clinical evidence.

## Remaining legal and technical blockers

1. Identify the human authors and rights holders of the original project and
   confirm authority over Copilot-assisted modifications.
2. Review contributor, employer, institution, and funder agreements.
3. Check source history for copied or adapted third-party code and record
   licenses/attributions.
4. Document research-use and redistribution permission separately for each
   of the four datasets; otherwise keep them excluded.
5. Decide whether to lock transitive dependencies and preserve applicable
   third-party license notices for any distributed package.
6. Verify branch protection, Actions permissions, environment reviewers,
   secret protection, and repository access in GitHub; none are verified.

No commit, push, remote, repository visibility change, or release was made.
