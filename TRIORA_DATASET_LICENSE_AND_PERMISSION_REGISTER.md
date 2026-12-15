# TRIORA Dataset License and Permission Register

Status: pre-publication register. Research-use permission and redistribution
permission are separate decisions. A blank, missing, or unverified field grants
no permission. Rows describe repository evidence only; they are not legal
advice or owner approval.

| Dataset | Source / acquisition evidence | License or permission record | Permission for research use | Permission for public redistribution | GitHub public storage | Research-use restrictions / open questions |
|---|---|---|---|---|---|---|
| PCOS | `datasets/PCOS Dataset.csv`; source provenance not documented in a local permission record. | Not located. | **Unverified.** Research-use scope and conditions are unknown. | **Unverified.** No redistribution grant established. | Not permitted until owner and privacy clearance. | Possible patient/file identifiers and health measurements; source, consent/ethics basis, and authority are unknown. |
| Thyroid | `datasets/thyroid/thyroid0387.data` and `datasets/thyroid+disease.zip`; UCI-style archive files are present locally. | Archive-specific terms and permission record not located. | **Unverified.** The existence of a public source or local copy does not establish research-use permission. | **Unverified.** No redistribution grant established. | Not permitted until archive terms and any additional conditions are verified. | Diagnosis/comment codes are not confirmed disease labels; source/version and license terms require confirmation. |
| Endometriosis | `datasets/endometriosis_data.csv`; source and dataset publication/license metadata not located. | Not located. | **Unverified.** Research-use scope and conditions are unknown. | **Unverified.** No redistribution grant established. | Not permitted until owner and privacy clearance. | Stage validity, leakage, representativeness, source, consent/ethics basis, and publication authority are unresolved. |
| Adenomyosis | `datasets/adenomyosis data file 1.csv`; source workbook has no local license/permission record. | Not located. | **Unverified.** Research-use scope and conditions are unknown. | **Unverified.** No redistribution grant established. | Not permitted. | 30 patient-like rows, 18 glossary rows, and 3 blank rows; patient authentication and consent are not established. |
| Public-permitted demonstration fixtures | Clearly labelled synthetic `TEST-ONLY` fixtures in `tests/`; not sourced from the local research files. | Generated for software testing; no human-subject source identified. | Not applicable to human-subject research; software testing only. | Content is synthetic, but publication authority for the generating source code remains subject to source ownership review. | Synthetic fixtures only, after source-code rights review and clear labelling. | Must not be presented as real observations, clinical evidence, or population estimates. |
| Approved public inputs | `datasets/public-permitted/<category>/<id>/<version>/`, if added; none currently registered. | Must include an exact license/permission reference and independent review. | Must be separately verified for the intended research purpose. | Must be explicitly verified for redistribution; research-use permission alone is insufficient. | Only after permission metadata and privacy review. | Public CI may validate only approved inputs; manual analysis requires environment protection. |

## Required evidence before public GitHub storage or research use

For each dataset, document the following separately:

- Owner or publisher identity and the authority of the person granting
  permission.
- Source URL, acquisition record, dataset version, and SHA-256 source hash.
- Exact license or written permission reference.
- Permitted research purposes, access conditions, and any restrictions on
  analysis, linkage, retention, or derived data.
- Permitted redistribution scope, including whether row-level data, samples,
  transformed copies, and aggregate outputs may be shared.
- De-identification method or attestation, if applicable.
- Consent and ethics basis, if applicable.
- Public disclosure approval and any attribution requirements.

Repository possession, prior research use, a public download link, or a Git
ignore rule is not evidence of either research-use or redistribution
permission.

## Controlled local datasets

PCOS, thyroid, endometriosis and Adenomyosis sources must remain local by
default. Generated row-level research and software datasets are also local-only
until reviewed.

The repository may include schemas, aggregate test fixtures, synthetic fixtures,
documentation and workflow code. It may include aggregate outputs only after
privacy review and a documented public-distribution decision.

## TRIORA source-code licensing status

No `LICENSE` file is present. The repository does not establish, from the
evidence reviewed here, who owns each source file or whether all contributors
have authority to grant a public license. No software license has been selected
or added. Repository visibility does not grant a right to reuse, modify, or
redistribute the code.

On 2026-12-14, the maintainer attested that TRIORA was independently developed,
that they are the sole human source-code developer, and that it was not an
employer, college, or institutional project. They also disclosed AI coding
assistance and stated there are no other human code contributors. This
attestation resolves those specific human-contributor questions for this
review, but does not establish the provenance of each AI-assisted file or rule
out copied third-party snippets. The maintainer must review and explicitly
confirm the AI-assisted file list before those files are included in a public
release. See `TRIORA_FINAL_SOURCE_PROVENANCE.md`.

The proposed software license has not been activated. The four source datasets
remain separate, are not asserted to be maintainer-owned, and are excluded
from the proposed software license. Dependency licenses do not license TRIORA.
These code rights are separate from the unresolved research-use and
redistribution decisions above.

## Synthetic demonstration

`scripts/run_synthetic_demo.py` creates temporary, schema-shaped fixtures and
uses the existing ingestion, validation, provenance, approval, and aggregate
analysis APIs. Generated artifacts are explicitly labelled
`SYNTHETIC_ONLY_`; the fixtures are not sourced from the local research files
and are not clinical observations or evidence.

## Maintenance

Every ingestion registry entry must record source, version, acquisition date,
permission status, access scope, schema version and source hash. Permission status
must be changed only after a documented owner/data-governance decision.
