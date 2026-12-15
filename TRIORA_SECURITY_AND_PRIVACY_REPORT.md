# TRIORA Security and Privacy Report

## Current status

**Technical privacy controls: partially implemented.**  
**External repository security controls: unverified.**

## Verified controls

- `.gitignore` excludes datasets, result directories, notebooks, registries,
  local environments, caches, secrets, private keys, and source-derived output
  patterns.
- Public-permitted input support is a narrow opt-in exception.
- Workflow permissions are `contents: read`.
- Checkout uses `persist-credentials: false`.
- Public workflows sparse-checkout code and explicitly public-permitted data
  only.
- Public workflows exclude the `restricted_data` marker.
- Synthetic demo uses temporary files and does not read local data.
- Legacy cleaner is side-effect-free on import and refuses in-place/existing
  derived writes.
- Registry and output paths are local-only by default.
- Search scans found no credential assignments or private-key patterns in
  public-facing project files.

## Findings

| Severity | Finding | Status |
|---|---|---|
| HIGH | Approver identity is not cryptographically or identity-provider authenticated by the registry. | Unresolved |
| HIGH | Permission status and reference are supplied metadata, not independently verified. | Unresolved |
| HIGH | GitHub environment required reviewers and branch protections are unverified because no repository/settings access exists. | Unresolved |
| HIGH | Registry stores resolved source paths and patient metadata assertions locally; `.triora/` must never enter Git. | Mitigated by ignore rules; operational control needed |
| MODERATE | Adenomyosis indices/serial values are exposed to in-memory pandas frames and logs only in reason codes, not row values. | Implemented |
| MODERATE | Public manual-analysis workflow uses `github.actor` as approver text; external environment reviewer is required to establish authorization. | Unresolved |
| LOW | Git is currently absent of a commit/HEAD; worktree files are untracked, not staged. | Review state not publication state |

## Sensitive-data controls

- Patient rows must remain outside public repositories.
- Historical outputs and plots must remain private unless individually
  disclosure-reviewed.
- Git ignore is a safety control, not a publication approval.
- Public CI must not receive restricted-data credentials or mounts.
- Workflow artifacts must include aggregate outputs only and must not include
  source files or registry databases.

## Secret protection

No active secret or private key was found in the reviewed text/configuration
scan. This is not evidence of a complete external secret inventory.
