# TRIORA Maintainer Decision Report

Review date: 2026-12-14

## Status

**NOT READY — HUMAN DECISIONS AND EVIDENCE ARE STILL REQUIRED.**

Completed technical audits have not been treated as approvals. The worktree
contains no commit, remote, tracked path, or staged path. No dataset, derived
research output, registry, notebook, local environment, or restricted
cleaning script has been approved for publication. The 44-file register
remains undecided.

## Decisions the maintainer must personally record

### 1. Rights holder and grant authority

Provide and attest:

- The legal copyright-holder name or authorized entity to identify in the
  project notice.
- The basis for authority to license each approved file.
- Whether any employer, institution, funder, contract, grant, collaboration,
  or third-party assignment affects the exact release files.
- Whether any other human contributed source, prose, template, design, or
  documentation material; identify each such contribution and permission or
  assignment evidence.
- Whether the authorized rights holder approves Apache-2.0 for the exact
  final file set.

Use the unsigned form in
`TRIORA_MAINTAINER_OWNERSHIP_DECLARATION_DRAFT.md`. A sole-developer
statement is useful evidence but does not independently establish legal
ownership or authority.

### 2. File-level publication decisions

For each of the **44 exact paths** in
`TRIORA_MAINTAINER_FILE_APPROVAL_REGISTER.md`, choose one:

- `APPROVE` — reviewed current exact file; publication and license authority
  confirmed; no unresolved third-party or sensitive content known.
- `EXCLUDE` — do not include in the first public release.
- `REQUEST CHANGES` — specify edits/evidence required; file remains excluded
  until the changed version is reviewed again.

Record reviewer, date, and notes for every row. Do not blanket-approve all
files based only on the maintainer's sole-developer statement. Do not assume a
file is approved because the earlier manifest placed it in B, because it is
synthetic, or because it is ignored by Git.

### 3. Source and AI provenance

For each approved source/test/workflow file, confirm:

- The maintainer's actual authorship/contribution.
- The role and extent of AI assistance, as far as known.
- Whether any source, snippet, template, example, prose, or implementation
  pattern was copied or adapted.
- Any known third-party contributor and required license/attribution.

If origin remains uncertain, exclude the file or provide provenance/license
evidence. The public-source search results in
`THIRD_PARTY_PROVENANCE_REPORT.md` are generic method-pattern matches, not
proof that TRIORA is original or that no exact match exists.

### 4. Public documentation disclosures

Individually decide whether to publish docs that identify dataset categories,
permission gaps, source-specific schema details, row-classification counts,
technical paths, or internal release decisions. In particular:

- Approve, redact, or exclude `TRIORA_DATA_GOVERNANCE.md`, which contains
  aggregate adenomyosis row counts.
- Approve, redact, or exclude the dataset permission register, which names
  local source paths and unresolved permission status.
- Exclude internal audit reports and drafts by default; publish only if a
  separate public purpose and disclosure review supports it.

### 5. License and notices

- Confirm Apache-2.0 or choose another license after rights review.
- Provide the authorized holder attribution.
- Explicitly authorize the grant over the exact approved file set.
- Resolve whether included code has NOTICE/attribution obligations. Do not
  invent a `NOTICE`.
- Only then replace the non-operative `LICENSE.draft` with the complete
  authoritative Apache-2.0 text. Keep the existing draft and any NOTICE draft
  non-operative until authorization.

The draft paperwork is prepared; authorization is not.

## Evidence to provide

1. **Identity/authority:** legal name/entity of the rights holder and a
   statement of authority to grant the proposed license.
2. **Contributor check:** written confirmation after reviewing the project
   history and working files for contractors, collaborators, students,
   reviewers, institutional/funder work, and external contributions.
3. **Contract check:** confirmation of relevant employer, institutional,
   grant, contract, or assignment restrictions, or counsel/institutional
   confirmation if uncertain.
4. **Per-file decisions:** completed register with a reviewer/date/decision
   for each of the 44 paths.
5. **Third-party source resolution:** source URL/license/permission and
   attribution for any known copied/adapted material, or file-level
   confirmation that none is known after review.
6. **License authorization:** signed or otherwise documented authorization
   under Apache-2.0 for the exact final file manifest.
7. **GitHub setup:** repository URL/owner and evidence of the protections in
   `GITHUB_GOVERNANCE_VERIFICATION.md`, plus hosted public-CI run IDs and
   inspected artifact/file lists.

Do not provide patient data or dataset contents as ownership evidence.

## What remains technically unresolved

| Item | Exact evidence/path | Current status | Next technical action |
|---|---|---|---|
| Public source-code exact-match assessment | `THIRD_PARTY_PROVENANCE_REPORT.md`; public GitHub searches used only generic Mann-Whitney/rank-biserial, bootstrap, and FDR-BH terms. | No exact match to TRIORA source established because source text was not submitted. Local 18-token screen is bounded to installed dependency sources. | If the maintainer expressly approves external disclosure of specific snippets, run an exact source comparison on only those snippets; otherwise use maintainer source-history evidence and keep uncertain files excluded. |
| Internal source overlaps | `scripts/run_public_analysis.py`, `scripts/validate_public_dataset.py`, `triora/cli.py`, `triora/analysis.py`, `triora/research_analysis.py`. | Four internal common token blocks were observed; they may be related project code, but chronology/origin is not known. | Maintainer confirms internal origin or documents an upstream source and its terms. |
| GitHub governance | Repository settings and Actions are unavailable; no verified project remote exists. Five workflow files have static configuration only. | Branch protection, PR reviews, Actions defaults, environment reviewers, security settings, access, hosted runs/artifacts are all unverified. | Identify target repo; configure protections; run permitted workflows; inspect settings, logs, artifacts and required checks. |
| Stale private-path workflow triggers | `.github/workflows/research-adenomyosis.yml`, `research-endometriosis.yml`, `research-thyroid.yml`. | Triggers refer to local private analysis paths not present in the corresponding sparse-checkout lists. No restricted data is checked out by the static checkout paths. | Remove stale trigger paths if the maintainer approves workflow edits; retest workflows. |
| License file | `LICENSE.draft`; active `LICENSE` absent. | Authorization and copyright-holder identity are missing. | Do not activate until authorization and exact file approvals are complete. |
| Dataset permissions | `TRIORA_DATASET_LICENSE_AND_PERMISSION_REGISTER.md`; four source families. | Research-use and redistribution permissions remain unverified. | Keep all source data and data-derived output private. This does not block a properly scoped code-only release. |
| Current release manifest and staging list | `TRIORA_PUBLIC_RELEASE_FILE_MANIFEST.md`; new approval docs are internal. | No final approved file set exists. Existing A-class entries are only four non-functional support files. | After decisions, generate a fresh path-and-hash manifest from only `APPROVE` rows, audit the full index, then generate an exact `git add` command. |

## Restricted-data boundary

Keep all of the following excluded, even if a future software license is
approved:

- All original and processed files under `datasets/`.
- All files under `research_results/`, `results/`, and data-derived
  `visualizations/`.
- All notebooks and local registries/databases.
- All local environments, caches, credentials, secrets, and private keys.
- The tagged `notebooks/analysis/adenomyosis_cleaning.py`; it reads a
  restricted source dataset, writes cleaned/missingness outputs, and prints
  data-derived summaries.
- All other C-class legacy/data-inspection scripts and internal-only audit
  documents unless separately authorized.

At this point `git ls-files`, the staged index, and configured remotes were
empty. The data/output hash check previously recorded 0 changed, 0 missing,
and 0 added files across 168 paths. Rerun these checks immediately before
future staging.

## Release manifest and staging command

**Not generated yet, intentionally.** No per-file maintainer decisions or
license authorization have been recorded. Producing a precise release
manifest or staging command now would require guessing which B-class files
the maintainer approves, contrary to the no-automatic-approval requirement.

When decisions are complete, the next safe deliverable should be a new
release manifest containing:

- Only paths marked `APPROVE`.
- Exact SHA-256 for each path.
- License and attribution scope.
- An explicit exclusion assertion for all dataset/output/private path families.
- A review record showing the staged paths equal the approved manifest.

The exact staging command should then be generated from that manifest—not
from the current B-class list—and checked with `git diff --cached --name-only`
before any future user-authorized commit. No commit, remote, or push is
authorized or performed by this report.
