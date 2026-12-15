# TRIORA Final Release and Scientific Review Report

**Report date:** 2026-12-14  
**Software version:** `0.1.0`  
**Final decision:** **B. TECHNICALLY COMPLETE — READY FOR INDEPENDENT SCIENTIFIC REVIEW, AWAITING PUBLICATION AUTHORIZATION**

## 1. Final implementation status

The existing implementation was retained. No functioning scientific method was
rewritten to obtain passing tests. The latest scientific remediation changes
remain part of the release-candidate worktree.

Key implementation evidence:

- Four research-area routing: PCOS, thyroid, endometriosis, and adenomyosis.
- Versioned schema catalog.
- Source hashing and source-change rejection.
- Missingness, duplicate, identifier, target, and leakage validation.
- Thyroid known/MISSING/UNKNOWN categorical summaries with explicit
  all-row denominators.
- Adenomyosis ambiguous and duplicate-record rejection.
- Safe legacy-cleaner implementation with no real-data execution.
- Synthetic/demo separation from genuine approval and analysis routes.
- Local approval/warning acknowledgement metadata.
- Aggregate-only approved analysis output.

No original dataset or historical result was modified.

## 2. Verified test results

### Clean Python 3.12.16 environment

A new temporary virtual environment was created with uv using CPython
3.12.16. `requirements-py312.lock` was synchronized offline with hash
validation.

| Verification | Result |
|---|---|
| Lock check | 24 packages checked; no changes required |
| Full suite | 68 passed, 1 skipped |
| Public-CI suite | 65 passed, 1 skipped, 3 deselected |
| Skip reason | `tests/test_ingestion.py::test_xls_ingestion_reads_an_existing_nonclinical_workbook`, because the XLS fixture was unavailable |

The full suite command was `python -m pytest -q -rs`.

The public-CI command was
`python -m pytest -q -rs -m "not restricted_data"`.

### Synthetic demonstration

The standalone command completed for PCOS, thyroid, endometriosis, and
adenomyosis. It generated 18 clearly labelled `SYNTHETIC_ONLY_` artifacts.
Repeated source and statistical-result hashes matched. The manifest reported:

- `synthetic_only=true`
- `clinical_evidence=false`
- `approval_status=not_approved_synthetic_only`
- `permission_status=not_applicable_generated_fixture`

Synthetic output is software-fixture evidence only, not clinical evidence.

### Protected-file integrity

A 168-file SHA-256 baseline was checked for:

- `datasets/`
- `research_results/`
- `visualizations/`
- `results/`
- `.triora/`
- `data/`

Final baseline/current counts were `168/168`, with **0 changed, missing, or
added protected files**. All 168 baseline paths remained ignored and 0 were
Git-tracked.

## 3. Release-candidate version

- Package version: `0.1.0`.
- Git repository: initialized locally, but **no commit exists**.
- Staged files: 0.
- Configured remotes: 0.
- Active branch: `master`.
- HEAD: no usable commit.
- A GitHub repository URL: none.
- A pushed commit hash: none.

The implementation is frozen as the current verified worktree for scientific
review, not for public release.

## 4. Scientific review package

The consolidated reviewer package is:

[TRIORA_INDEPENDENT_SCIENTIFIC_REVIEW_PACKAGE.md](TRIORA_INDEPENDENT_SCIENTIFIC_REVIEW_PACKAGE.md)

It covers:

1. Technical architecture.
2. Research methodology.
3. Disease-specific analytical workflows.
4. Statistical calculations and interpretation.
5. Data validation and rejection rules.
6. Reproducibility and test evidence.
7. Synthetic demonstration instructions.
8. Limitations and future validation requirements.

Supporting detailed evidence remains in the existing technical, governance,
statistical, remediation, and test documents. No additional overlapping audit
cycle was opened.

## 5. Scientific status

TRIORA is research software, not a diagnostic product.

| Area | Current status |
|---|---|
| PCOS | Exploratory label comparisons only. The source, meaning, and classification criteria for `PCOS (Y/N)` remain unverified. |
| Thyroid | Known/MISSING/UNKNOWN category output corrected and tested. Diagnosis labels and clinical validity remain unverified. |
| Endometriosis | Architecture and exploratory methods implemented; stage validity and leakage remain unresolved. |
| Adenomyosis | Synthetic end-to-end classification/rejection tested. Real-source validity and population authentication remain unresolved. |
| Synthetic demo | Working, reproducible, explicitly synthetic, and independent of genuine approval routes. |

No claim of diagnostic accuracy, clinical validity, patient benefit, or
clinical readiness is supported.

## 6. Repository URL

No repository URL is available. The public GitHub repository search found
several unrelated repositories with similar names, but the local project has
no authenticated owner identity or confirmed repository name.

No GitHub account identity was verified:

- `gh` was unavailable.
- No authenticated GitHub CLI session was found.
- No Git remote or credential-based repository operation was available or
  configured.

The GitHub MCP tooling was able to inspect public repository searches, but
could not provide verified account ownership, repository creation, branch
protection, or push authorization.

## 7. License status

No active `LICENSE` or `NOTICE` exists.

- Apache-2.0: preferred candidate only.
- MIT: evaluated and not selected.
- `LICENSE.draft`: non-operative.
- `NOTICE.draft`: non-operative.
- Legal copyright-holder identity: not supplied.
- Express license authorization: not supplied.
- 44-file maintainer approval: not completed.

No license or copyright authorization was fabricated. Apache-2.0 was not
activated.

## 8. Public-file approval status

The existing register identifies 44 B-class files requiring maintainer
confirmation. The human decision fields are blank. No file is to be considered
approved solely by this report or by an earlier sole-developer attestation.

Only 4 low-risk configuration/dependency files were previously listed as
content-approved in the internal manifest:

- `.gitignore`
- `pytest.ini`
- `requirements.txt`
- `requirements-py312.lock`

This four-file status does not authorize the public source release and does
not resolve the 44 file approvals or license.

## 9. GitHub and repository security status

The following external settings were not verified and cannot be inferred from
repository files:

- Authenticated GitHub account and account ownership.
- Correct repository name and existence.
- Repository visibility.
- Branch protection.
- Required pull-request reviews.
- GitHub Actions permissions.
- Environment protection and required reviewers.
- Secret protection and repository access.
- Artifact retention and download policy.
- Dependency/security alert configuration.
- Workflow runner/data boundary.

No repository, remote, branch, environment, secret, workflow setting, branch
rule, or release was created.

## 10. Exact remaining blockers

### A. Rights and provenance

1. Supply and verify the legal copyright-holder name or authorized entity.
2. Review and record the decision for every one of the 44 B-class files.
3. Confirm no third-party code, copied snippet, template, prose, data
   schema, employer, institution, funder, contractual right, or external
   contributor overrides that authority.
4. Complete the signed ownership/license authorization for the exact final
   release file set.

### B. License and attribution

1. Explicitly authorize Apache-2.0 over the exact approved files.
2. Create the active license only from the unmodified authoritative Apache
   text.
3. Determine from the final provenance and bundled-distribution review whether
   an active NOTICE or third-party attribution is required.
4. Revalidate third-party notices if dependencies or source content change.

### C. Data publication

1. Keep all PCOS, thyroid, endometriosis, adenomyosis datasets and derived
   outputs private.
2. Do not publish any dataset or research output until owner/publisher,
   research-use, redistribution, privacy, and public-disclosure evidence is
   verified.
3. Keep notebooks, registries, credentials, local environments, and internal
   audit reports private.

Dataset redistribution does not need to block a source-only release, but only
after the source-code rights and file approvals above are complete.

### D. GitHub publication

1. Establish an authenticated GitHub account/session and verified repository
   owner.
2. Choose and record the repository name and visibility.
3. Create or select the repository only after the approved allowlist and active
   license are ready.
4. Configure branch protection, required reviews, Actions permissions,
   environment reviewers, secrets, access, and security checks.
5. Stage only the exact approved-file manifest.
6. Inspect the staged diff and confirm private paths are excluded.
7. Run final tests.
8. Obtain explicit maintainer authorization for the commit and push.

No GitHub actions were performed because verified account/repository
authorization and publication rights are absent.

## 11. No publication

No commit was created.

No remote was created.

No repository visibility was changed.

No push or release was created.

No dataset or restricted output was uploaded.

No private path was staged.

No active license was created.

No GitHub-side setting was claimed to be enabled.

## 12. Next authorized decision

Publication remains blocked until the maintainer provides verifiable:

- Rights-holder identity and authority.
- Apache-2.0 grant authorization.
- 44-file approval decisions.
- Verified third-party provenance and notice obligations.
- An authenticated GitHub owner/session and repository target.
- The required GitHub environment and branch protections.

This report makes no legal determination and does not substitute for
independent scientific or legal review.
