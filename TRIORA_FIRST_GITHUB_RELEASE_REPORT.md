# TRIORA First GitHub Release Report

Audit date: 2026-12-14

> Historical snapshot. This report is superseded by
> `TRIORA_FINAL_PRE_PUBLICATION_REPORT.md`; use that report for the current
> file classification, ownership attestation, lock file, and test results.

## Final decision

# NOT READY — EXPLAIN REMAINING BLOCKERS

The worktree has been prepared for a controlled review, but a first public
GitHub initialization is not approved. Dataset redistribution permissions
remain unverified, TRIORA source-code ownership and licensing authority are
unresolved, and the repository's code and workflows remain human-review items.
No `LICENSE` was created.

## Audit and data-protection findings

- The file audit covered 30,453 regular files, including hidden/nested entries,
  ignored paths, `.git/`, and the local `venv/`. The path-by-path classification
  is in [TRIORA_PUBLIC_RELEASE_FILE_MANIFEST.md](TRIORA_PUBLIC_RELEASE_FILE_MANIFEST.md).
- All 45 files under `datasets/` are private. This includes the four original
  condition sources, the thyroid archive/tree, and processed copies.
- All 99 files under `research_results/`, all 3 files under `results/`, all
  generated visualization artifacts, and the exploratory notebooks remain
  private until separately reviewed.
- The candidate-public documentation scan found no personal absolute Windows
  path. A heuristic credential scan found no GitHub/AWS token, private-key PEM,
  password assignment, or client-secret assignment pattern. Such scans do not
  prove absence of all sensitive information.
- No database/registry or credential/key file was found outside `.git/` and
  `venv/`. The release manifest still classifies any registry or secret added
  later as private.
- The GitHub Actions category workflows use read-only repository permissions
  and sparse-checkout only the relevant `datasets/public-permitted/<category>/`
  tree plus code, tests, and configuration. A regression test checks that no
  broad `datasets/`, research-output, or registry path is added. The manual
  workflow checks only the public-permitted tree and uploads its explicit
  aggregate run artifact path. GitHub environment reviewer settings require
  independent maintainer verification.

## Dataset and software rights

The dataset register records all four research datasets as having unverified
research-use permission and unverified redistribution permission. Source
ownership/provenance, license terms, consent or ethics basis, de-identification
approval, and public-disclosure authorization have not been established.
Repository possession and successful analysis do not grant permission.

Separately, no evidence reviewed establishes authorship/ownership and licensing
authority for every TRIORA source file or contributor. Third-party code and
copied-code provenance remain unresolved. The source provenance and dependency
license results are in `TRIORA_SOURCE_CODE_PROVENANCE_REPORT.md` and
`TRIORA_DEPENDENCY_LICENSE_AUDIT.md`. Public repository visibility does not
grant a software reuse license. Resolve ownership and authority before selecting
and adding a `LICENSE`.

## Synthetic demonstration

`scripts/run_synthetic_demo.py` generates temporary schema-shaped fixtures and
uses the existing ingestion, validation, provenance, approval, and aggregate
analysis APIs for PCOS, thyroid, endometriosis, and adenomyosis. The CLI
completed successfully. Every generated output filename was prefixed
`SYNTHETIC_ONLY_`; the manifest states `clinical_evidence: false`. Source-input
hashes and statistical-result hashes matched across two independent runs for
all four categories. The demo reads no original dataset and does not change
historical results.

## Test and integrity results

Clean isolated environment: Python 3.12.16 with dependencies installed from
`requirements.txt`.

- Full suite: **45 passed, 1 skipped**.
- Public-CI selection: **42 passed, 1 skipped, 3 deselected**.
- The skipped test requires a nonclinical XLS macrodata fixture unavailable in the
  installed `statsmodels` package (`XLS fixture is not available in this
  environment`).
- Existing regression checks against local adenomyosis and thyroid sources are
  preserved and marked `restricted_data`; they ran in the authorized local
  worktree. Category CI explicitly excludes that marker and the restricted
  files from checkout. Synthetic regression cases cover the same software
  behavior in CI. No test assertions were weakened.
- A pre/post SHA-256 comparison covered 168 files across `datasets/`,
  `research_results/`, `results/`, and `visualizations/`: **0 changed, 0
  missing**.
- Python 3.12 compatibility was verified locally for this dependency
  resolution. A GitHub-hosted run has not been performed because there is no
  remote or GitHub repository.

The test and integrity results do not establish clinical validity, dataset
compatibility, permission, or diagnostic accuracy.

## Git and release state

- Branch: unborn `master`; no commits.
- Tracked files: none.
- Staged files: none.
- Remotes: none.
- No commit, push, remote, repository-visibility change, release, or dataset
  upload was performed.
- `README.md`, `CONTRIBUTING.md`, Actions documentation, governance guidance,
  limitations guidance, `.gitignore`, and dependency pins were prepared.
- Existing source-code rights are unresolved; documentation alone is not a
  complete initial release.

## Remaining blockers

1. Obtain written redistribution permission or applicable licenses for each
   of the four research datasets; otherwise continue to exclude them.
2. Obtain maintainer/legal confirmation of source-code ownership and authority
   to license TRIORA; review contributor, employer/funder, and third-party code
   obligations. Only then select/add a software `LICENSE`.
3. Review all B-class items and confirm the explicit release allowlist in the
   file manifest. Do not stage the worktree broadly.
4. Verify GitHub environment required reviewers and branch protections outside
   the repository.

The GitHub-side verification checklist is in
`TRIORA_GITHUB_GOVERNANCE_CHECKLIST.md`.

## First GitHub initialization commands — not executed

After all blockers are resolved and the staged diff has been reviewed, use
explicit staging only. Replace the owner/repository placeholders with the
approved GitHub destination. These commands have **not** been run:

```powershell
git add -- .gitignore README.md CONTRIBUTING.md requirements.txt LICENSE `
  pytest.ini `
  TRIORA_DATASET_LICENSE_AND_PERMISSION_REGISTER.md TRIORA_DATA_GOVERNANCE.md `
  TRIORA_LIMITATIONS_AND_RISKS.md TRIORA_REPRODUCIBILITY_GUIDE.md `
  TRIORA_PUBLIC_RELEASE_FILE_MANIFEST.md TRIORA_FIRST_GITHUB_RELEASE_REPORT.md `
  docs\github_actions.md docs\scientific_limitations.md `
  .github\workflows\publish-public-analysis.yml `
  .github\workflows\research-adenomyosis.yml `
  .github\workflows\research-endometriosis.yml `
  .github\workflows\research-pcos.yml .github\workflows\research-thyroid.yml `
  triora scripts tests
git diff --cached --name-status
git diff --cached --check
git diff --cached --stat
# Stop if any staged path is not on the approved manifest allowlist.
git commit -m "Initialize TRIORA public repository" `
  -m "Co-authored-by: Copilot <223556219+Copilot@users.noreply.github.com>"
git branch -M main
git remote add origin https://github.com/<OWNER>/<REPOSITORY>.git
git push -u origin main
```

Do not run these commands while the decision above remains NOT READY. The
`LICENSE` staging path is deliberately conditional: create it only after
publication rights are confirmed.
