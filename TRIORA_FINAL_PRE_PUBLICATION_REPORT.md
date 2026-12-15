# TRIORA Final Pre-Publication Report

Audit date: 2026-12-14  
Decision: **NOT READY — EXPLAIN REMAINING BLOCKERS**

## Executive decision

TRIORA's restricted datasets and historical research outputs can remain
private while a source-only release is prepared. However, the current public
allowlist contains only four approved files and is not a functional software
release. Proposed source code, workflows, tests, and publication-facing
documentation still require explicit file-level maintainer review. No active
software license exists. Do not initialize a public repository or push a
release until the blockers below are closed.

The maintainer's statement that they independently developed the project and
are its sole human developer is recorded as an attestation. It does not by
itself clear each AI-assisted file, establish a legal copyright-holder name,
or rule out copied third-party code.

## A. Approved for publication

These four files are approved on current content and provenance evidence:

- `.gitignore`
- `pytest.ini`
- `requirements.txt`
- `requirements-py312.lock`

They are not sufficient for a usable public release. The lock contains
dependency names, versions, and package hashes; it does not license TRIORA or
grant rights to dependency code.

## B. Requires explicit human confirmation

Do not include these files in a public release until the maintainer has
reviewed each file and explicitly confirmed its publication and licensing.
This list includes 24 AI-assisted software, test, and workflow files and 20
documentation, notice, and draft files.

### Source, tests, and workflows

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

The source scan found no explicit copyright/SPDX/upstream notices or known
copied source file. It was not a source-to-source similarity analysis; absence
of a notice is not proof that no third-party code was adapted.

### Documentation, notices, and drafts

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

The release review reports and drafts are internal working documents. Their
B classification is not a recommendation to publish them.

## C. Must remain private

The complete file inventory and classifications are in
`TRIORA_PUBLIC_RELEASE_FILE_MANIFEST.md`. The following exact path families
and named files are excluded, regardless of Git ignore status:

- All files under `datasets/` (45), `research_results/` (99), `results/` (3),
  `visualizations/` (21), and `notebooks/` (12).
- All files under `.git/` (475), `venv/` (29,737), `.pytest_cache/` (6), and
  any `__pycache__/` directory (31 files).
- `04_fix_thyroid.py`
- `Untitled-1.py`
- `Untitled-1.py.before_thyroid_fix.bak`
- `Untitled-2.py`
- `prepare_triora_final_validation.py`
- `inspect_datasets.py/inspect_datasets.py`
- `INDEPENDENT_IMPLEMENTATION_AUDIT.md`
- `TRIORA_CORRECTIVE_IMPLEMENTATION_REPORT.md`
- `TRIORA_FINAL_READINESS_ASSESSMENT.md`
- `TRIORA_FINAL_SCIENTIFIC_VALIDATION_REPORT.md`
- `TRIORA_GITHUB_RELEASE_AUDIT.md`
- `TRIORA_GITHUB_RELEASE_RECHECK.md`
- `TRIORA_PUBLICATION_RIGHTS_AND_COMPATIBILITY_REPORT.md`
- `TRIORA_SOURCE_CODE_PROVENANCE_REPORT.md`
- Any present or future local database, registry, credential, secret, private
  key, temporary output, or restricted-data path.

All four original dataset families remain private. Research-use permission and
redistribution permission are separate and both are unverified in the current
register. No dataset, restricted output, registry, or local environment is
included in the release allowlist.

## Source ownership and code provenance

The maintainer attested that TRIORA was independently developed, that they are
the sole human source-code developer, that it was not developed under a
college, employer, or institutional project, and that there are no other
human contributors. The maintainer disclosed AI coding assistance and
separately confirmed that the research datasets belong to other sources and
are not theirs to redistribute.

The repository does not have usable commit history or a remote to establish
file-by-file history. The 24 AI-assisted source, test, and workflow files
listed above still require individual review and approval. The provenance scan
did not identify known copied third-party source, but did not perform a
similarity analysis.

## Dependency lock and license audit

- `requirements-py312.lock` contains 24 resolved package versions and 596
  SHA-256 hashes for a universal Python 3.12 resolution.
- The lock was regenerated twice with uv 0.13.10 and the outputs were
  byte-identical.
- A clean Python 3.12.16 environment installed it with
  `pip install --require-hashes -r requirements-py312.lock`; `pip check`
  passed.
- License declarations and bundled license files were examined for all nine
  direct and 15 transitive packages. No dependency-license conflict was
  identified for separate install-time dependencies. The dependencies are not
  vendored and remain separately licensed.
- Some packages do not declare a single SPDX identifier. `openpyxl` and
  `et-xmlfile` were verified from wheel metadata without a separate license
  file in the inspected wheel. Component terms for NumPy, SciPy, Matplotlib
  fonts, and fonttools assets require their own notices if those assets are
  redistributed. `xlrd` has an additional advertising/attribution condition.
  The audit is not a full source-archive or SBOM review.

See `TRIORA_DEPENDENCY_LICENSE_AUDIT.md` and `THIRD_PARTY_NOTICES.md` for the
package-level evidence. A future bundled distribution needs separate review
and preservation of each applicable notice.

## Software license recommendation

**Recommended, conditionally: Apache-2.0.** Compared with MIT, Apache-2.0
includes an express patent license and clearer contribution terms; MIT is
simpler but has no express patent grant. The audited dependency licenses do
not prevent licensing TRIORA under Apache-2.0 while dependencies remain
separate.

No effective `LICENSE` or `NOTICE` has been created. `LICENSE.draft` and
`NOTICE.draft` are non-operative. Do not activate them until:

1. The maintainer has approved the listed AI-assisted files and completed a
   third-party provenance review.
2. The authorized copyright-holder name/entity is supplied; none is recorded
   in the repository or current attestation.
3. The final source inventory determines whether any third-party attribution
   or NOTICE content is required.
4. The complete authoritative Apache-2.0 text is used without alteration.

No `NOTICE` content should be invented. An Apache project NOTICE is
conditional; the current evidence does not establish copied third-party source
requiring one. Do not publish either draft as an active grant.

## Public documentation and scientific claims

The reviewed README and scientific documentation describe TRIORA as a
research workflow, not a diagnostic product. They disclaim clinical
validation, diagnostic accuracy, patient benefit, and population inference.
They explain dataset compatibility, validation, provenance, reproducibility,
and evidence stability. The governance register distinguishes research use
from redistribution and leaves the four dataset permissions unresolved.

The proposed documentation uses labelled synthetic fixtures and does not
present synthetic output as clinical evidence. The governance document
contains data-derived aggregate row classifications; it remains in B until
the maintainer approves its disclosure. Internal historic reports with local
paths or research details are C.

Automated scans of the proposed source/documentation paths found no current
user-home absolute paths or credential assignments matching the scan patterns.
This does not prove that all sensitive content, copied code, or disclosure
risk is absent. C-class internal reports were excluded from the release
allowlist.

## Verification results

### Tests and synthetic demonstration

In the isolated Python 3.12.16 environment:

- Full suite: **52 passed, 1 skipped** (`python -m pytest -q`).
- Public-CI selection: **49 passed, 1 skipped, 3 deselected**
  (`python -m pytest -q -m 'not restricted_data'`).
- The skipped test requires an XLS macrodata fixture unavailable in the
  installed statsmodels package; this is not a demonstrated Python 3.12
  incompatibility.
- Synthetic demonstration completed for PCOS, thyroid, endometriosis, and
  adenomyosis. It exercised ingestion, schema/variable validation,
  data-quality checks, aggregate statistics, provenance, and repeat-run
  stability. It reported `clinical_evidence: false`; all 18 generated files
  were prefixed `SYNTHETIC_ONLY_`.

The synthetic demonstration works as a software check. Its results are not
clinical evidence, and its source files remain in B pending review.

### Data integrity, Git state, and Actions

- Compared the pre-test baseline with current hashes for **168** files under
  `datasets/`, `research_results/`, `results/`, and `visualizations/`:
  **0 changed, 0 missing, 0 added**.
- Git reports **0 tracked files, 0 staged paths, and 0 remotes**. The worktree
  contains untracked project files. No commit, push, or remote was created.
- All five workflows use the hash-locked Python 3.12 install and sparse
  checkout of code plus explicitly public-permitted inputs. Their test
  selection excludes `restricted_data`; no restricted local data is staged
  or tracked. These are repository-file checks, not a hosted GitHub Actions
  run.
- No GitHub repository exists to inspect. Branch protection, PR reviews,
  repository/org Actions permissions, environment required reviewers, secret
  protection, access controls, and runner configuration remain unverified.

## Remaining blockers

1. Explicit file-level human review and approval of the 24 proposed
   AI-assisted code, test, and workflow files.
2. Review for copied/adapted third-party code; current checks were not a
   similarity analysis.
3. Supply the authorized copyright-holder name/entity and approve final
   Apache-2.0 license text; decide whether a NOTICE is required from verified
   source findings.
4. Review the 20 B-class documentation, notices, and drafts before any are
   published. In particular, approve disclosure of aggregate details in the
   dataset governance documentation.
5. Before enabling workflows or calling the release controlled, verify
   GitHub-side branch protection, required reviews, Actions permissions,
   environment protections, secret protection, access, and runner/data
   boundaries.

Dataset permissions do not block a code-only release if every dataset and
derived result stays excluded. They do block publishing any of the four
dataset families or data-derived outputs.

## Conditional first initialization and push commands

Do not run these commands until all blockers are closed, the final
human-reviewed allowlist is approved, and an active `LICENSE` has been
created. They are provided for future maintainer execution only. The owner and
repository name must replace the URL placeholders; no remote currently
exists.

PowerShell commands:

```powershell
git switch -c main
git add -- .gitignore CONTRIBUTING.md README.md LICENSE requirements.txt requirements-py312.lock pytest.ini `
  .github/workflows/publish-public-analysis.yml `
  .github/workflows/research-adenomyosis.yml `
  .github/workflows/research-endometriosis.yml `
  .github/workflows/research-pcos.yml `
  .github/workflows/research-thyroid.yml `
  scripts/build_comparison_report.py scripts/run_public_analysis.py `
  scripts/run_synthetic_demo.py scripts/validate_public_dataset.py `
  tests/test_corrective_regression.py tests/test_ingestion.py `
  tests/test_schema_catalog.py tests/test_synthetic_demo.py `
  triora/__init__.py triora/__main__.py triora/analysis.py triora/cli.py `
  triora/config/dataset_schemas.json triora/ingestion.py triora/registry.py `
  triora/research_analysis.py triora/row_classification.py triora/thyroid.py `
  triora/version_stability.py `
  THIRD_PARTY_NOTICES.md TRIORA_DATA_GOVERNANCE.md `
  TRIORA_DATASET_LICENSE_AND_PERMISSION_REGISTER.md `
  TRIORA_LIMITATIONS_AND_RISKS.md TRIORA_REPRODUCIBILITY_GUIDE.md `
  TRIORA_STATISTICAL_METHODS.md TRIORA_TECHNICAL_ARCHITECTURE.md `
  docs/github_actions.md docs/research_ingestion.md docs/scientific_limitations.md
git diff --cached --name-only
git diff --cached --check
git commit -m "Initial controlled public release"
git remote add origin https://github.com/<OWNER>/<REPOSITORY>.git
git push -u origin main
```

This conditional allowlist deliberately excludes datasets, research outputs,
visualizations, notebooks, local environments, internal audit reports,
`LICENSE.draft`, and `NOTICE.draft`. Recheck every staged path before the
commit. Commands above have **not** been executed.
