# TRIORA GitHub Release Recheck

Audit date: 2026-12-13

Scope: controlled pre-GitHub-push recheck after repository protection changes.
No source dataset or historical research output was modified. No commit, push,
remote creation, release, upload or staged change was performed.

## Final decision

# NOT APPROVED — ISSUES REMAIN

Repository protection is substantially improved, but GitHub public storage
permission for the four biomedical datasets is unverified. The repository also
has no commit or remote and remains entirely untracked. A controlled push may
only proceed after data-owner clearance and an independently reviewed staging
allowlist.

## Changes made

### Repository protection

- Expanded `.gitignore` to exclude local environments, generated research
  artifacts, result and visualization directories, ingestion state, credential
  files, temporary files and source-derived patient-like outputs.
- Preserved `datasets/public-permitted/` and `datasets/public-permitted/**`
  as an explicit opt-in.
- Added no ignore rule that hides existing source code or useful documentation.
- Did not add, stage or track files.

### Dataset governance

- Added
  [TRIORA_DATASET_LICENSE_AND_PERMISSION_REGISTER.md](/C:\Users\DELL\OneDrive\triora\TRIORA_DATASET_LICENSE_AND_PERMISSION_REGISTER.md).
- Recorded PCOS, thyroid, endometriosis and Adenomyosis permission as unverified.
- Recorded local-only/controlled processing as the default.
- Documented that synthetic TEST-ONLY fixtures are permitted for public software
  demonstration and must not be presented as real findings.
- Documented no currently approved public-permitted input.

### Public-safe demonstration

- Existing pytest fixtures use synthetic TEST-ONLY values.
- No fabricated patient observation is declared as real research data.
- Public workflows validate only declared public-permitted inputs.
- Identifier-bearing source schemas remain rejected or require separate reviewed
  deidentified schemas.

## Data protection verification

Git ignore checks confirmed the following are ignored:

- `datasets/PCOS Dataset.csv`
- `datasets/thyroid/thyroid0387.data`
- PCOS, Adenomyosis and thyroid software/research outputs
- `research_results/` generated outputs
- `visualizations/` generated outputs
- `results/` generated outputs
- `.triora/` local registry data

Git ignore checks confirmed:

- `datasets/public-permitted/test/metadata.json` is not ignored.
- New public-permitted files remain available only through an explicit opt-in.

No original dataset or historical output was modified during this recheck.

## Source integrity

The following source hashes were reverified:

| File | SHA-256 |
|---|---|
| `datasets/PCOS Dataset.csv` | `933df81b3a9d399acf61668f081fd1f62a84e325c3f931238be114565ad528cc` |
| `datasets/endometriosis_data.csv` | `0f296c2ca21d78f2ac772d1824efff003623f065cc42468d321f0b8bd9bd1252` |
| `datasets/adenomyosis data file 1.csv` | `cf33e39acf82747da66587a1a1d0676b5c0e315bcb299f653a80613775acf4aa` |
| `datasets/thyroid/thyroid0387.data` | `4a20d104d4607afd7b1a477af5aa4381a2027f36cc7027f44bc2bd5a50c6724d` |

The exact hashes match the values expected in the repository audit.

## Clean test verification

Clean environment installed from `requirements.txt`:

- 39 tests passed.
- 1 test skipped.
- The skipped test is an XLS package-fixture availability case.
- Release-protection tests verified source/output ignore behavior and public
  opt-in behavior.
- Artifact allowlist tests verified that source datasets and the SQLite registry
  are not in the upload path.

## Secret and identifier verification

No credential-pattern matches were found for:

- GitHub tokens.
- AWS access-key patterns.
- Private-key PEM blocks.
- Password or client-secret assignments.

No `.env`, private key or credential file was found outside ignored caches.
Text scans are heuristic and do not replace secret scanning or data-owner review.

## Git and tracking verification

Verified:

- Branch: `master`
- No commits in the current branch.
- No tracked files.
- No staged files.
- No remote configured.
- No remote or repository visibility change.
- No commit or push occurred.

Git still contains session-object history from the environment, but the current
branch is unborn and no project files are currently tracked. This must be
distinguished from a repository clean history decision.

## GitHub Actions verification

All category workflows use least-privilege `contents: read`.

Immutable references:

| Action | Commit |
|---|---|
| `actions/checkout` | `11d5960a326750d5838078e36cf38b85af677262` |
| `actions/setup-python` | `a26af69be951a213d495a4c3e4e4022e16d87065` |
| `actions/upload-artifact` | `ea165f8d65b6e75b540449e92b4886f43607fa02` |

The manual artifact workflow points to the generated run directory only.
Source datasets and `.triora/` registry are not explicit artifact allowlist
members. GitHub environment required reviewers remain externally configurable
and cannot be proven from repository text.

## File classifications

### SAFE TO PUSH after reviewed staging

- `triora/`
- `scripts/`
- `tests/`
- `requirements.txt`
- `.github/workflows/`
- `.gitignore`
- `TRIORA_DATASET_LICENSE_AND_PERMISSION_REGISTER.md`
- Existing technical and governance reports that contain no absolute local paths,
  source identifiers or patient-like output values.

Absolute-path and source-hash review is still required for each documentation
file before staging.

### REQUIRES HUMAN REVIEW

- Every TRIORA report and prior audit.
- Legacy notebooks and original scripts.
- Aggregate and statistical output CSV/JSON/PNG files.
- Public-permitted input metadata and data, if later added.
- GitHub environment/branch protection settings.
- Source redistribution and data-owner permissions.

### MUST NOT BE PUSHED

- All source datasets and archives.
- `datasets/processed/`.
- All final `*_research_dataset.csv` files.
- All final `*_software_input.csv` files.
- Row-level thyroid, PCOS, endometriosis or Adenomyosis outputs.
- Generated visualization and result directories.
- Local virtual environments, cache directories and registries.
- Credentials and private-key material.

## Remaining unresolved issues

1. No local license or redistribution evidence was found for any of the four
   biomedical datasets.
2. No data-owner, ethics, consent or de-identification approval was documented.
3. GitHub environment required reviewers cannot be confirmed from repository
   files alone.
4. Existing aggregate/row-like outputs remain local and must not be staged.
5. The first branch and first commit do not exist.
6. One clean XLS fixture test remains skipped by package availability.

No clinical validation or diagnostic performance claim is supported by this
repository audit.
