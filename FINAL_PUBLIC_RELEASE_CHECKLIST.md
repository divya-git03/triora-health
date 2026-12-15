# TRIORA Final Public Release Checklist

Review date: 2026-12-14

## Final decision

# NOT READY — EXPLAIN REMAINING BLOCKERS

The local data boundary is holding: no files are tracked or staged, no remote
or commit exists, and representative private paths are ignored. However, the
44 B-class files have no recorded maintainer decisions, the copyright holder
and license authorization are unresolved, the third-party similarity screen
is bounded rather than comprehensive, and no GitHub repository settings or
hosted Actions run can be verified.

Do not create a public repository, activate a license, or run the conditional
commit/push commands below until the blockers marked release-blocking are
closed.

## Release-blocker register

| Exact file or setting | Evidence inspected | Current status | Required human decision | Recommended corrective action | Blocks public release? |
|---|---|---|---|---|---|
| 24 source, test, and workflow files listed in `FINAL_FILE_REVIEW_REGISTER.md` | File existence/content scope, tokenized Python sources, source-marker scan, four intra-project overlap pairs; no Git history. | No file-level maintainer approvals recorded. | For each exact current revision, approve/exclude/request changes; confirm AI-assisted origin and no known third-party material. | Complete and date every register row. Exclude every unapproved path from staging. | **Yes** for every file selected for public release. |
| 20 docs/drafts/notices in `FINAL_FILE_REVIEW_REGISTER.md` | Read README, CONTRIBUTING, governance/permission register, dependency audit, limitations/method/architecture, Actions/docs and existing drafts/reports. | No file-level publication/disclosure approvals recorded. Several files are internal audit documents, drafts, or contain source-derived aggregate detail. | Decide individually which public-facing documents are necessary and safe. | Exclude internal reports and drafts by default. Review/remove unapproved data-derived details before any document is staged. | **Yes** for any selected file; no blocker if excluded. |
| `notebooks/analysis/adenomyosis_cleaning.py` | Inspected tagged file: reads `datasets/adenomyosis data file 1.csv`, writes cleaned output and missingness report under `datasets/processed/`, prints data-derived row counts and a hemoglobin summary. `.gitignore` ignores `notebooks/`. | Private data-processing script; must remain excluded. It removes two named identifiers from one output but retains other clinical fields; no public permission established. | No approval requested for current release; keep private unless data-owner/privacy review and separate authorization are completed. | Do not stage or include in sparse checkout; do not publish its outputs. | **No** if excluded; **yes** if anyone proposes publication or execution on public CI. |
| `.gitignore` | Inspected rules; `git check-ignore -v` confirmed representative dataset, results, visualization, notebook, registry, and environment paths ignored. | Previously A-class; static ignore behavior verified for representatives. Ignore status is not publication permission. | Confirm no exception or force-add will include private paths. | Use explicit staging allowlist and check staged paths before commit. | No by itself; private-path checks remain required. |
| Private source datasets: all `datasets/` files | Permission register says research-use and redistribution rights unverified for PCOS, thyroid, endometriosis, adenomyosis. Representative files are ignored. | Not approved for redistribution. | None for code-only publication; owner permission required before any dataset use in public repo. | Keep every original and processed dataset excluded; only add future public-permitted inputs with documented rights/privacy review. | **No** if excluded; **yes** if any are staged or published. |
| Derived and historical outputs: `research_results/`, `results/`, `visualizations/`, notebooks and registries | Manifest, `.gitignore`, tagged script, prior hash comparison (168 files, zero changed/missing/added), representative ignore checks. | Restricted/private by default; no disclosure approval. | Decide separately only if aggregate outputs are ever proposed. | Exclude all outputs and registries; preserve historical files unchanged. | **No** if excluded; **yes** if any are staged or published. |
| GitHub Actions workflow files (`.github/workflows/*.yml`) | Static review: all declare read-only contents permission; pinned SHA actions; sparse checkout; locked install; public-safe tests. Manual workflow uses `research-analysis`; category triggers contain stale local-path references. | Intended restrictions in YAML; hosted execution and external settings not verified. | Approve workflow files and choose whether manual workflow should be disabled until protections are configured. | Remove stale private-path triggers where approved; run on GitHub only after repository setup; inspect logs/artifacts. | **Yes** before enabling or publishing workflow automation. |
| GitHub repository identity, visibility, branch protection, required reviews/checks | Local Git has no remote or commit. Public search returned a separate same-name construction-supply-chain repository; no identity link. | No target repository/settings verified. | Identify owner/repository; configure private-first or explicitly approved visibility; set independent reviews and required checks. | Verify actual rule/ruleset and test PR before public contribution intake. | **Yes** before controlled public initialization. |
| GitHub Actions token/action settings, environment protection, runner boundary | Local workflow YAML only; no repo/org settings or run logs. | UNVERIFIED. `research-analysis` reviewers and hosted runner policies unverified. | Confirm read-only defaults, action allowlist, required environment reviewers, self-review policy and no restricted data/secret mounts. | Follow `GITHUB_GOVERNANCE_VERIFICATION.md`; keep manual workflow disabled if not protected. | **Yes** before enabling Actions. |
| GitHub security/access settings | No repository or settings page accessible. | Secret scanning/push protection, Dependabot, access, MFA, collaborators all UNVERIFIED. | Confirm least-privilege access, MFA, secret protection, dependency alerts, and no exposed credentials. | Record settings evidence and review collaborators/secrets before initialization. | **Yes** before enabling public collaboration/Actions; security assurance cannot be claimed otherwise. |
| Rights holder and active license (`LICENSE.draft`; missing `LICENSE`) | Maintainer attestation, no Git history, no copyright header found in source scan, draft contains holder placeholder. | Copyright holder/legal grant authority not independently established; no effective license. | Supply authorized copyright holder name/entity and explicitly authorize Apache-2.0 for the exact approved file set. | Keep draft non-operative until authority and exact file approvals are recorded; then use full official Apache text. | **Yes** for public software source release. |
| Third-party code and attribution (`THIRD_PARTY_PROVENANCE_REPORT.md`, `NOTICE.draft`) | Local normalized 18-token screen: 18 project Python files vs 4,281 installed dependency Python files; no reported match. Four overlaps within TRIORA. No external code corpus/search. | No confirmed copied code; comprehensive third-party origin is unresolved. | Confirm known origins of snippets, templates, prose, code and AI-assisted suggestions. Decide NOTICE from verified evidence. | Resolve questionable origins; document mandatory attributions. Do not invent NOTICE content. | **Yes** if any selected source has unresolved third-party material; otherwise NOTICE may be omitted. |
| Dependency license obligations (`requirements-py312.lock`, `TRIORA_DEPENDENCY_LICENSE_AUDIT.md`) | Audited 24 locked packages and bundled wheel metadata/license files; no source is intentionally vendored. | No conflict identified for separate install-time dependencies; bundled-distribution obligations remain conditional. | Confirm distribution is source-only with dependencies installed separately, or complete bundle/SBOM review. | Preserve licenses if packaging dependencies; refresh audit on lock changes. | No for source-only if obligations remain separate; yes for unreviewed bundled distribution. |
| New internal review artifacts (`FINAL_FILE_REVIEW_REGISTER.md`, `THIRD_PARTY_PROVENANCE_REPORT.md`, `COPYRIGHT_AND_LICENSE_READINESS.md`, `GITHUB_GOVERNANCE_VERIFICATION.md`, this file) | Created as this review's audit trail; they contain status and blocker statements. | Internal review files; not included in the proposed public allowlist. | Decide later if any redacted general guidance should be public. | Exclude these audit artifacts from the first public commit by default; preserve locally. | No if excluded. |

## Data and repository integrity confirmation

At this review:

- `git ls-files`: **0** tracked paths.
- `git diff --cached --name-only`: **0** staged paths.
- `git remote -v`: **0** remotes.
- Verified `HEAD`: absent; repository has no commits.
- `git check-ignore -v` confirmed ignores for representative PCOS, thyroid,
  endometriosis and adenomyosis source paths, row-derived research output,
  results, visualization output, the tagged adenomyosis script, local
  registry, and `venv/`.
- The prior integrity comparison covered 168 files in data/output trees:
  **0 changed, 0 missing, 0 added**. No datasets or historical outputs were
  modified in the preceding release-preparation validation.
- The tagged adenomyosis cleaning script remains ignored/private and is not
  part of the reviewed source allowlist.

This state is a point-in-time local check. Re-run it immediately before any
future staging. Ignore rules are not a substitute for reviewing the index.

## Publication allowlist status

The earlier release manifest identifies four A-class files:

- `.gitignore`
- `pytest.ini`
- `requirements.txt`
- `requirements-py312.lock`

Those files alone are not a functional licensed software release. All 44
confirmation files remain B-class and must not be added unless the maintainer
records approval for each exact file. All C-class files remain excluded.
The five new review reports are internal audit artifacts and should also be
excluded from the initial public repository unless separately redacted and
approved.

## Exact first-commit and push commands

**Do not run these commands now.** No public file selection has human approval,
no active `LICENSE` exists, and there is no verified owner/repository URL.
After completing the decisions above, build the staging command using only
paths marked `APPROVE` in `FINAL_FILE_REVIEW_REGISTER.md`, plus the four
current A-class files and the authorized active `LICENSE`. Do not stage
`LICENSE.draft`, `NOTICE.draft`, internal reports, any C-class file, or any
path merely because Git ignores it.

PowerShell release gate and safe command sequence (the `<...>` values are
placeholders and must be replaced by the authorized owner):

```powershell
# Preflight: run from the repository root after human review.
git status --short --branch
git ls-files
git diff --cached --name-only
git remote -v

# Create the initial branch only after the approved allowlist and active LICENSE exist.
git switch -c main

# Add only the exact paths whose current revisions are marked APPROVE.
# This explicit list must be assembled by the maintainer from the completed register.
git add -- .gitignore pytest.ini requirements.txt requirements-py312.lock LICENSE <APPROVED_PATH_1> <APPROVED_PATH_2>

# Stop unless every staged path is on the signed-off allowlist and none is private.
git diff --cached --name-only
git diff --cached --check
git status --short

# Commit only after independently reviewing the staged-path output.
git commit -m "Initial controlled public release"

# Add the real repository URL only after the owner has verified it.
git remote add origin https://github.com/<OWNER>/<REPOSITORY>.git
git remote -v
git push -u origin main
```

The `<APPROVED_PATH_n>` entries are deliberately not populated: this review
cannot choose or approve files for the maintainer. Do not execute this
placeholder command. Once the file register and repository identity are
approved, replace the placeholders with the exact selected paths and rerun
the release gate. No command above has been executed.
