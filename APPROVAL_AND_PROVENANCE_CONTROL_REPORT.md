# Approval and Provenance Control Report

## Synthetic demonstration is not an approval

`scripts/run_synthetic_demo.py` now:

- Generates only temporary synthetic inputs.
- Submits them with `permission_status=unknown` and no permission reference.
- Confirms the registry record remains `pending`.
- Does not call `DatasetRegistry.approve_dataset` or
  `run_approved_analysis`.
- Writes manifest values `not_approved_synthetic_only` and
  `not_applicable_generated_fixture`, with `clinical_evidence=false`.

Tests monkeypatch both genuine-analysis routes to raise if called. The
standalone run generated all four research areas and repeated results matched.
Therefore a synthetic fixture cannot serve as its own maintainer approval in
the demo path.

## Genuine approval record

The registry requires a recorded approval, permission status `verified`, a
valid access scope, passing validation, warning acknowledgement when warnings
exist, and nonempty approver/reason fields. It persists warning codes
acknowledged at approval time. The analysis gate blocks warning-bearing
records without acknowledgement metadata, including migrated older records.
Approved-run metadata distinguishes recorded values from verification:

- `approver_as_recorded` is stored as supplied.
- `approver_identity_verification` is `not_performed_by_registry`.
- Permission status and reference presence are recorded separately from
  `permission_verification`, which states software verification was not
  performed.

The public workflow supplies `github.actor` as the approver for its
`workflow_dispatch` run. Repository membership, environment required
reviewers, and branch/repository protection settings were not verified in this
local task. A locally invoked CLI can still be given an arbitrary approver
string; registry metadata alone is not proof of identity or authorization.

## Dataset permission status

`permission_status=verified` and `permission_reference` are assertions stored
by the application; the application does not independently inspect a license,
permission letter, or source terms. This implementation change does not
resolve redistribution rights. PCOS, thyroid, endometriosis, adenomyosis
datasets, and derived research outputs remain private until their respective
rights and privacy decisions are documented.

## Status

| Control | Status | Required evidence or decision |
|---|---|---|
| Synthetic fixture approval separation | Corrected and tested | No further software change identified. |
| Warning acknowledgement persistence and gate | Corrected and tested | A human must still review and acknowledge the warning codes for an authorized dataset. |
| Approver authentication | Unresolved | Verify authorized maintainer identity and enforce required review/permission settings in GitHub or another trusted approval system. |
| Dataset permission verification | Unresolved | Provide verifiable redistribution terms or written permission for each source and derived output. |
| GitHub environment protection | Unresolved locally | An authorized repository administrator must verify environment reviewers, branch protection, Actions permissions, secrets, and repository access settings in GitHub. |

No original or restricted dataset was approved. Test-only synthetic records
used temporary registry approvals only to exercise the acknowledgement gate.
No publication approval was changed, and no GitHub setting, remote, commit, or
push was created during this work.
