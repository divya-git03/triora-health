# TRIORA Copyright and License Readiness

Review date: 2026-12-14

## Decision

**Copyright authority is not independently established. No effective project
license is ready to publish.** The maintainer's statement supports a good-faith
ownership account, but it does not identify the legal copyright holder, prove
the status of every file, resolve AI-assisted provenance, or provide an
express authorization to grant a public license over the exact release set.

The existing `LICENSE.draft` and `NOTICE.draft` are approval drafts only. They
are not operative license files. No active `LICENSE` or `NOTICE` has been
created, and none should be activated on the evidence currently recorded.

## Ownership and contributor evidence

| Question | Evidence inspected | Current finding | Required decision/evidence | Release blocker? |
|---|---|---|---|---|
| Human developer(s) | Maintainer's 2026-12-14 written attestation recorded in `TRIORA_FINAL_SOURCE_PROVENANCE.md`. | Maintainer says they independently developed TRIORA, are its sole human source-code developer, had no employer/college/institutional project, and had no other human contributors. | Confirm this remains accurate for all 44 files in `FINAL_FILE_REVIEW_REGISTER.md`; record exact author/copyright-holder identity and authority. | Yes, for a licensed public software release. |
| Per-file human ownership | Current working tree; no usable commit history, tracked files, or remote. | Repository evidence cannot establish file-by-file authorship or chronology. | Maintainer must review every proposed code/test/workflow file and documentation file; exclude or resolve any uncertain contribution. | Yes, for every selected B-class file. |
| Employer, institution, funder | The same maintainer attestation; no independent employment/funding records reviewed. | No competing ownership was reported, but not independently verified. | Confirm no agreement, funding condition, or third-party assignment affects the exact release files. | Yes if unresolved for any selected file. |
| Other human contributors | Maintainer attestation; local repository has no usable Git history. | No other contributors reported; repository evidence cannot independently verify. | Confirm no contractor, collaborator, student, reviewer, or other person contributed protectable material. | Yes if any contributor is found without permission. |
| AI assistance | Maintainer disclosed AI coding assistance; prior provenance report identifies 24 proposed software/test/workflow files as AI-assisted. | Tool/model and per-file suggestion provenance are not recorded; this is neither proof of infringement nor proof of independent ownership. | Confirm review of each file, no known reproduced third-party code, and that the maintainer is willing and legally authorized to grant the proposed rights. Obtain legal advice if required by jurisdiction or publisher. | Yes for the selected AI-assisted files until resolved. |
| Copyright notices | Scans of the proposed code paths for copyright/SPDX/license/upstream headers. | No source-code copyright/SPDX headers found by the recorded scan. This does not prove no copyright exists or that the source is unencumbered. | Confirm any existing rights or notice obligations and identify correct holder attribution. | Yes until the holder and authority are established. |
| Third-party code | Local token similarity and source-marker scans, described in `THIRD_PARTY_PROVENANCE_REPORT.md`. | No qualifying exact-match signal against the installed package-source corpus; the screen is incomplete. | Resolve any known copied/adapted source and its license/attribution before approval. | Yes for unresolved material in selected files. |
| Dataset ownership | Maintainer says source datasets belong to separate sources and are not theirs to redistribute; permission register distinguishes research use from redistribution. | No dataset permission is granted by the TRIORA source license. All four source families and outputs stay excluded. | Keep excluded unless each source owner supplies documented rights and privacy approval. | No for source-only software publication; yes for any dataset/output publication. |

## File-level review and author identity

`FINAL_FILE_REVIEW_REGISTER.md` lists all 44 confirmation files and contains
blank decision fields. No maintainer approval is recorded in this workspace.
The files must not be treated as approved merely because this report describes
them or because the maintainer previously attested to sole human development.

The repository does not supply a legal name or authorized entity for the
copyright line shown in `LICENSE.draft`. A user account name, display name, or
project name must not be substituted without the holder's direction and
authority.

The actionable per-file approval interface is
`TRIORA_MAINTAINER_FILE_APPROVAL_REGISTER.md`. The separate
`TRIORA_MAINTAINER_OWNERSHIP_DECLARATION_DRAFT.md` distinguishes maintainer
authorship, AI-assisted work, dependencies, other human contributors,
institutional/contractual claims, and research data, and includes an unsigned
Apache-2.0 authorization section. Both are drafts for the rights holder's
review; neither transfers rights or activates a license.

## Apache-2.0 evaluation

**Conditional recommendation: Apache License 2.0.**

Apache-2.0 is a reasonable candidate for a source-only TRIORA release because
it grants explicit patent rights and includes express conditions for
redistribution, attribution notices, modifications, and contributions. MIT
is shorter and simpler but has no express patent grant. Neither license
resolves ownership, authorship, data rights, clinical claims, or repository
settings.

### Compatibility evidence

- The 24 dependency versions are installed separately; their code is not
  intentionally vendored in the proposed source set. Dependency packages
  retain their own licenses. On the evidence in
  `TRIORA_DEPENDENCY_LICENSE_AUDIT.md`, no license conflict was identified
  for a source-only project license applied to TRIORA files only.
- If an installer, source archive, container, executable, or other combined
  distribution bundles dependencies, each package and subcomponent's notice
  obligations must be reviewed and met. In particular, the audit records
  distinct component terms in NumPy, SciPy, Matplotlib fonts, and fonttools,
  and a specific attribution condition for `xlrd`.
- The package-level review is not an exhaustive source-archive/SBOM review and
  does not establish that no dependency code was copied into TRIORA.
- Dataset files, patient-level records, derived research outputs, local
  registries, and generated outputs are outside the proposed TRIORA software
  license. Do not include them in a public release or license claim.
- Workflows reference separate GitHub Actions by commit SHA. Those actions
  are external services/dependencies, not vendored code; their licenses and
  terms remain separate.

### Required LICENSE decision

`LICENSE.draft` records Apache-2.0 as a non-operative proposal and contains a
copyright-holder placeholder. Before creating an active `LICENSE`:

1. The authorized rights holder must be identified and explicitly authorize
   the grant over the exact files being released.
2. The maintainer must complete the 44 file decisions and close the
   provenance questions for every selected file.
3. Any third-party notices must be resolved from verified source evidence.
4. The active file must contain the complete unmodified Apache-2.0 text from
   the Apache Software Foundation's authoritative source:
   <https://www.apache.org/licenses/LICENSE-2.0>
5. The release manifest and staging allowlist must be rechecked after the
   active file is created.

No license text or copyright holder has been fabricated here. This report
does not itself authorize a license.

### Required NOTICE decision

No copied third-party source or upstream NOTICE content has been confirmed.
Apache-2.0 does not require inventing a project NOTICE to name dependencies
that are installed separately. Keep `NOTICE.draft` non-operative. After
provenance review:

- If no upstream notice is included in TRIORA's Work, omit an active `NOTICE`
  unless the rights holder chooses to add an accurate project notice.
- If an upstream NOTICE or attribution is found in included code, reproduce
  only the verified required notices and preserve their terms.
- Keep dependency component notices in the dependency audit/third-party
  notices and in any actual bundled distribution as required by those
  package licenses.

## Exact unresolved decisions

1. **Rights holder:** Who is the legal copyright holder for the exact public
   source files, and what name/entity should appear in notices?
2. **File approvals:** Has the maintainer personally reviewed and approved
   each selected file in `FINAL_FILE_REVIEW_REGISTER.md`?
3. **Provenance:** Does the maintainer know of any source, templates, prose,
   or code copied/adapted from a third party, including in AI-assisted files?
4. **Contributor authority:** Can the maintainer confirm no unreported human,
   employer, institutional, funder, or contractual rights apply?
5. **License grant:** Does the authorized rights holder approve Apache-2.0
   for the exact reviewed release set?
6. **NOTICE:** Did the final source review identify any NOTICE or attribution
   requirement that must accompany TRIORA itself?
7. **Dataset/data boundary:** Will every original dataset, row-level or
   historical output, registry, notebook, data-processing script, and
   restricted artifact remain outside public Git?

## Status

- Apache-2.0: **preferred candidate, not approved or active**.
- MIT: **evaluated; not selected**.
- `LICENSE`: **absent**.
- `LICENSE.draft`: **non-operative approval draft**.
- `NOTICE`: **absent**.
- `NOTICE.draft`: **non-operative; no verified attribution content**.
- Copyright-holder identity: **not supplied**.
- Dataset redistribution: **unverified; all datasets remain private**.
- Release decision: **blocked until the exact selected files have a verified
  rights holder and recorded human approvals**.
