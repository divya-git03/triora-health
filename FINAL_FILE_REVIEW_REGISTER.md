# TRIORA Final File Review Register

Review date: 2026-12-14

## Status key

- **LOCAL REVIEW: COMPLETE / HUMAN DECISION: PENDING** means the path and
  relevant repository evidence were examined for this release review. It does
  not mean the maintainer has approved the file.
- **HUMAN DECISION REQUIRED** means the maintainer must choose `APPROVE`,
  `EXCLUDE`, or `REQUEST CHANGES`, then record date and initials/signature.
- No file is approved by this register. Do not interpret blank decision fields
  as consent.

The register contains the 44 files previously classified as requiring
confirmation: 24 source/test/workflow files and 20 documentation/draft files.
The human decision column is intentionally blank. These decisions cannot be
made on the maintainer's behalf.

## Maintainer decision fields

For each row, record:

`Decision: [APPROVE / EXCLUDE / REQUEST CHANGES] | Reviewer: [name] | Date: [YYYY-MM-DD] | Notes: [optional]`

`APPROVE` confirms the maintainer reviewed that exact current file, has
authority to publish it, approves its contents and intended license, and has
no known third-party source or data disclosure requiring separate treatment.
Any material edit invalidates that decision and requires a new review.

## Source, tests, and workflows — 24 files

| File | Local evidence inspected | Current status | Human decision required | Recommended corrective action | Blocks public release? |
|---|---|---|---|---|---|
| `.github/workflows/publish-public-analysis.yml` | Workflow declares read-only `contents`, sparse checkout of `datasets/public-permitted`, lock install, manual inputs, `research-analysis` environment, and limited artifact upload. | Local configuration reviewed; GitHub environment settings unverified. | Confirm workflow intent, action revisions, inputs/outputs, disclosure boundary, and right to publish. | Keep disabled until the environment has verified required reviewers and branch restrictions; review output allowlist. | Yes, if included or enabled before review. |
| `.github/workflows/research-adenomyosis.yml` | Workflow trigger references local analysis paths; checkout is sparse and excludes `datasets/` outside the public-permitted subtree; tests exclude `restricted_data`. | Local configuration reviewed; stale private-path triggers noted. | Confirm intended public workflow and its path filters. | Remove obsolete private notebook/script path filters if approved; verify hosted runner and no secrets/data mounts. | Yes, if included before review. |
| `.github/workflows/research-endometriosis.yml` | Read-only permission, pinned checkout/setup/upload actions, sparse checkout of only public-permitted category inputs, lock install; path filters reference a local visualization script. | Local configuration reviewed; public Actions settings unverified. | Confirm intended public workflow and trigger paths. | Remove stale private script/notebook path filters if approved; retain sparse checkout and `restricted_data` exclusion. | Yes, if included before review. |
| `.github/workflows/research-pcos.yml` | Read-only permission, pinned actions, sparse checkout of the public-permitted PCOS subtree, lock install, public-safe test selector. | Local configuration reviewed; GitHub settings unverified. | Confirm workflow intent and file-level authority. | Validate branch/PR triggers and hosted-runner policy before enabling. | Yes, if included before review. |
| `.github/workflows/research-thyroid.yml` | Read-only permission, pinned actions, sparse checkout of the public-permitted thyroid subtree, lock install, public-safe test selector; triggers mention private legacy paths. | Local configuration reviewed; GitHub settings unverified. | Confirm workflow intent and trigger paths. | Remove obsolete private legacy path filters if approved; keep all local thyroid sources excluded. | Yes, if included before review. |
| `scripts/build_comparison_report.py` | Python-tokenized for local similarity screening; source/imports and public-output role require maintainer provenance confirmation. | No third-party match in the bounded local screen; authorship not established by Git history. | Confirm original authorship, purpose, output disclosure, and no copied/adapted code. | Review source line by line; record any external source or exclude. | Yes, if included before review. |
| `scripts/run_public_analysis.py` | Python-tokenized; reads only the intended public-permitted tree by default and routes local registry/output paths; internal overlap with `triora/cli.py` was detected. | Local similarity overlap appears internal; legal origin unresolved. | Confirm authorship and that any shared logic is original TRIORA code. | Inspect the 33-token overlap with CLI; document common internal origin or refactor only if needed. | Yes, if included before review. |
| `scripts/run_synthetic_demo.py` | Python-tokenized; prior recorded run generated four-category fixtures and `SYNTHETIC_ONLY_` outputs. | Synthetic behavior previously verified; code ownership still requires confirmation. | Confirm all values are synthetic, source-independent, and approved for release. | Retain synthetic labels and rerun after any substantive edit. | Yes, if included before review. |
| `scripts/validate_public_dataset.py` | Python-tokenized; reports an internal overlap with CLI serialization/error handling. | Local similarity overlap appears internal; legal origin unresolved. | Confirm authorship and internal origin of shared code. | Inspect shared block and ensure no source rows, identifiers, or local paths are emitted. | Yes, if included before review. |
| `tests/test_corrective_regression.py` | Python-tokenized; test contains literal paths for private datasets/outputs as ignore/assertion fixtures, not data contents. | No dataset contents found in scanned test paths; human provenance/content approval pending. | Confirm paths are harmless test strings and fixtures are synthetic. | Keep tests from opening or embedding private input data; approve path strings explicitly. | Yes, if included before review. |
| `tests/test_ingestion.py` | Python-tokenized; a full line-by-line human review is not evidenced by history. | Test source present; human provenance and fixture review pending. | Confirm fixtures are synthetic and test cases are original/approved. | Inspect fixtures and captured outputs for accidental real observations. | Yes, if included before review. |
| `tests/test_schema_catalog.py` | Python-tokenized; schema assertions are paired with the schema catalog. | Human provenance and schema-disclosure approval pending. | Confirm schema definitions do not reveal restricted source-specific information and are publishable. | Review each field, target, identifier, and leakage flag against publication purpose. | Yes, if included before review. |
| `tests/test_synthetic_demo.py` | Python-tokenized; prior recorded run covered repeatability and synthetic output labeling. | Synthetic test role established; human provenance approval pending. | Confirm expected outputs and fixtures contain no real data or clinical claims. | Review and approve as synthetic-only test code. | Yes, if included before review. |
| `triora/__init__.py` | Python-tokenized; package metadata/version exports reviewed at module scope only. | Human origin and license grant pending. | Confirm authorship and publication rights. | Review all current contents and approve under the selected license. | Yes, if included before review. |
| `triora/__main__.py` | Python-tokenized; entry point delegates into package CLI. | Human origin and license grant pending. | Confirm authorship and authority to publish. | Verify intended public command surface; approve or exclude. | Yes, if included before review. |
| `triora/analysis.py` | Python-tokenized; 41-token overlap with `research_analysis.py` found in descriptive-statistic handling. | Internal overlap needs source-origin confirmation; no dependency match in bounded screen. | Confirm both files are independently authored TRIORA code and not adapted from external source. | Inspect common block and record whether shared project source or copied/adapted material. | Yes, if included before review. |
| `triora/cli.py` | Python-tokenized; serialization/error-handling blocks overlap the two public scripts. | Internal overlap needs source-origin confirmation; no dependency match in bounded screen. | Confirm shared blocks were created for this project and are approved. | Review common blocks and any embedded local paths/output behavior. | Yes, if included before review. |
| `triora/config/dataset_schemas.json` | Schema file exists; associated tests/catalog are present. | Clinical/source-specific schema disclosure and rights review pending. | Confirm schema labels/fields are original, non-confidential, and safe to publish. | Review every category/variable against source documentation and dataset permissions. | Yes, if included before review. |
| `triora/ingestion.py` | Python-tokenized; controlled ingestion, validation, provenance, and local paths are described in project docs. | Function-level human review and code-origin confirmation pending. | Confirm authorship, safe error messages, and no patient data/path disclosure. | Review error/log/registry handling and approve exact file revision. | Yes, if included before review. |
| `triora/registry.py` | Python-tokenized; SQLite registry writes provenance/approval metadata. | Function-level human review and code-origin confirmation pending. | Confirm ownership, metadata minimization, and intended local-only handling. | Review schema and logs for sensitive paths, identifiers, or data rows; approve or exclude. | Yes, if included before review. |
| `triora/research_analysis.py` | Python-tokenized; 41-token overlap with `analysis.py` found in descriptive-statistic handling. | Internal overlap needs source-origin confirmation; no dependency match in bounded screen. | Confirm source origin and intended scientific behavior. | Review common statistical block and confirm it is not copied from an external package. | Yes, if included before review. |
| `triora/row_classification.py` | Python-tokenized; handles source-specific row eligibility rules. | Data-derived rule provenance and ownership review pending. | Confirm rule source, intended interpretation, and publication rights. | Compare rules to source documentation; avoid exposing any row-level examples. | Yes, if included before review. |
| `triora/thyroid.py` | Python-tokenized; parser/generator relates to thyroid source format and may encode source-specific conventions. | Third-party dataset terms and code provenance require review. | Confirm parser logic is original and no dataset sample or restricted row is embedded. | Review constants and fixtures; keep thyroid source files private. | Yes, if included before review. |
| `triora/version_stability.py` | Python-tokenized; performs version/schema comparison utilities. | Human source and intended interpretation review pending. | Confirm authorship, comparison assumptions, and no unsupported evidence claims. | Review warnings and output schemas; approve under selected license. | Yes, if included before review. |

## Documentation, notices, and drafts — 20 files

| File | Local evidence inspected | Current status | Human decision required | Recommended corrective action | Blocks public release? |
|---|---|---|---|---|---|
| `CONTRIBUTING.md` | Read for synthetic-only rules, restricted data exclusion, and non-operative license language. | No obvious sensitive data; publication approval pending. | Confirm project policy and contribution terms. | Approve exact version; align license text after the license decision. | Yes, if selected for publication. |
| `README.md` | Read; states no clinical validation, explains reproducibility/provenance, synthetic outputs, and license status. | Content reviewed; maintainer publication approval pending. | Confirm claims, scope, project identity, and public readiness. | Approve claims and citations; do not imply clinical validation. | Yes, if selected for publication. |
| `LICENSE.draft` | Read; Apache-2.0 proposal with unresolved copyright-holder placeholder, explicitly non-operative. | Draft only; not an active license. | Supply authorized holder name and explicitly authorize grant. | Keep as draft until review; replace with complete authoritative license text only after authorization. | Yes for a software publication; do not publish as operative. |
| `NOTICE.draft` | Read; says no third-party source is confirmed and no similarity analysis was done. | Draft only; no verified notice content. | Decide whether any attribution is required after provenance review. | Do not activate or invent attribution; likely omit final NOTICE if no qualifying notice is found. | No if omitted; yes if required notice obligations are unresolved. |
| `THIRD_PARTY_NOTICES.md` | Read with the dependency audit; records dependency/component notices and caveats. | Dependency facts were audited from installed wheel evidence; publication approval pending. | Confirm accuracy and intended distribution model. | Keep dependencies unvendored; refresh if lock changes; preserve source-level notices if bundling later. | Yes if included; otherwise not a software-rights blocker. |
| `TRIORA_DATA_GOVERNANCE.md` | Read; includes 51-row adenomyosis classification counts and local-data rules. | Contains aggregate data-derived detail; public disclosure decision pending. | Explicitly approve or require removal of aggregate counts. | Prefer removing source-derived counts from public docs unless separately disclosure-cleared. | Yes if included with unapproved details. |
| `TRIORA_DATASET_LICENSE_AND_PERMISSION_REGISTER.md` | Read; records permission uncertainty, source file paths, and synthetic boundaries. | Sensitive-source metadata and legal status disclosed; publication approval pending. | Confirm that naming sources/categories and evidence gaps is safe to disclose. | Publish only a reviewed redacted register; do not publish datasets or derived records. | Yes if included. Dataset files themselves remain excluded. |
| `TRIORA_DEPENDENCY_LICENSE_AUDIT.md` | Read; 24-package lock and package/component license evidence, with limitations. | Audit content available; maintainer legal review pending. | Confirm sources, exact terms, and obligations. | Revalidate upon lock changes; do not present audit as legal advice. | Yes if included. |
| `TRIORA_FINAL_PRE_PUBLICATION_REPORT.md` | Read; prior report has exact release decision and candidate allowlist. | Internal readiness report with legal and inventory statements; do not treat as public documentation. | Decide whether any portion is appropriate to publish. | Exclude from initial public repository; preserve internally. | No if excluded; yes if chosen as public content. |
| `TRIORA_FINAL_SOURCE_PROVENANCE.md` | Read; contains attestation, AI-assisted list, and unresolved similarity caveat. | Internal provenance record; publication would disclose process details. | Confirm factual accuracy and whether it should be public. | Keep internal unless a redacted public provenance statement is desired. | No if excluded. |
| `TRIORA_FIRST_GITHUB_RELEASE_REPORT.md` | Read; historical release snapshot, explicitly superseded. | Historical/internal report. | Decide whether to retain privately or exclude from publication. | Exclude from initial public commit; do not overwrite historical record. | No if excluded. |
| `TRIORA_GITHUB_GOVERNANCE_CHECKLIST.md` | Read; accurately marks all settings unverified. | Internal preflight checklist; GitHub settings not evidence. | Confirm whether to publish a general governance checklist. | Exclude internal verification record or publish a generalized policy only after review. | No if excluded. |
| `TRIORA_LIMITATIONS_AND_RISKS.md` | Read; describes scientific/software limitations and dataset-specific uncertainties. | Content reviewed; public approval pending. | Confirm project-specific risk statements and source disclosure. | Preserve no-clinical-claim wording; approve exact wording. | Yes if selected. |
| `TRIORA_PUBLIC_RELEASE_FILE_MANIFEST.md` | Read; classifies private data and internal reports, contains inventory counts. | Internal manifest; current counts are snapshot-based and may drift. | Decide whether a sanitized release manifest should be public. | Exclude as an internal audit artifact; maintain privately and regenerate before staging. | No if excluded. |
| `TRIORA_REPRODUCIBILITY_GUIDE.md` | Read; describes local authorized data use and synthetic demo. | Content reviewed; source/data disclosure approval pending. | Confirm examples and commands are safe for public users. | Check paths/commands and ensure no permission is implied. | Yes if selected. |
| `TRIORA_STATISTICAL_METHODS.md` | Read; documents exploratory methods and caveats. | Content reviewed; method claim approval pending. | Confirm formulas, assumptions, and uncertainty interpretation. | Validate statements against implementation; preserve limitations. | Yes if selected. |
| `TRIORA_TECHNICAL_ARCHITECTURE.md` | Read; identifies modules and local data/registry boundaries. | Content reviewed; technical disclosure approval pending. | Confirm architecture statements and module names. | Check against code; exclude any restricted deployment detail. | Yes if selected. |
| `docs/github_actions.md` | Read; documents sparse checkout and restricted-data exclusions. | Static workflow description reviewed; GitHub-side controls unverified. | Confirm statements are limited to repository YAML, not actual enabled settings. | Keep explicit “not verified in GitHub” language. | Yes if selected. |
| `docs/research_ingestion.md` | Read; includes controlled-data commands and placeholder path examples. | Content reviewed; check local path and policy disclosure. | Confirm examples and workflow are safe to publish. | Retain only generic placeholder paths; verify no source-specific values. | Yes if selected. |
| `docs/scientific_limitations.md` | Read; contains scientific limitations and synthetic-only caveats. | Content reviewed; publication approval pending. | Confirm limitations are accurate and appropriately conservative. | Keep explicit lack of clinical validation and evidence claims. | Yes if selected. |

## Decision summary

- Files listed: **44**.
- Assistant-side review and local provenance screening: performed to the scope
  described in each row; not a legal determination.
- Maintainer decisions recorded: **0**.
- Files with human publication approval: **0**.
- Files approved for publication solely by this register: **0**.

The four files previously marked A in the release manifest
(`.gitignore`, `pytest.ini`, `requirements.txt`, and
`requirements-py312.lock`) remain separate. This register does not promote or
demote them. The 44 B files remain excluded until reviewed and individually
approved. All C-class files, including the tagged adenomyosis cleaning
script, remain private.
