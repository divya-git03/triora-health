# TRIORA Personal Authorship and Provenance Register

Assessment date: 2026-12-14

## Purpose and evidence standard

This register records what the currently available evidence does and does not
show for the same 44 proposed files in
`TRIORA_MAINTAINER_FILE_APPROVAL_REGISTER.md`. It does **not** make or change
publication approvals.

Evidence considered:

1. The maintainer's statement that they independently developed TRIORA, were
   the only human code contributor, and did not develop it under an
   institutional project. This is a **maintainer attestation**, not
   independent proof.
2. `TRIORA_FINAL_SOURCE_PROVENANCE.md`, which records file-level
   Copilot-assisted creation or modification for the 24 source/test/workflow
   paths listed below, without line-level history.
3. Session/tool history identifying certain documentation files created or
   modified with AI assistance. The local Git repository has no usable
   commits, tracked files, or remote, so original file versions and line
   diffs cannot be reconstructed.
4. Local token similarity screening and generic public-method searches
   described in `THIRD_PARTY_PROVENANCE_REPORT.md`. These do not prove
   originality or identify the author of any line.
5. Local source files, function/class declarations, and document headings.
   A symbol's presence identifies review scope only; it is not evidence that
   a particular person wrote that symbol.

## Classification meanings

- **Personally authored portion:** only recorded where a specific file and
  portion can be connected to evidence. The broad project-level attestation
  is recorded separately and is not expanded into line-level claims.
- **AI-generated/AI-assisted:** recorded only where the existing provenance
  report or session history documents involvement. Unless stated otherwise,
  the exact AI-authored text or lines are unknown.
- **AI-assisted then modified by maintainer:** no file-level evidence in the
  available record identifies exact AI output subsequently edited by the
  maintainer. Do not infer this from the sole-developer attestation.
- **Third-party-derived:** no copied source file is confirmed. “Not
  confirmed” is not equivalent to “none”; exact source-origin comparison was
  not run against a comprehensive public corpus.
- **Confidence:** confidence in the evidence category, not confidence in
  legal ownership.

The portion-level authorship fields are intentionally conservative. For all
44 files, no line- or function-level authored/AI-modified map was preserved.
Where a file is marked AI-assisted, that is a file-level fact and does not
mean every line was AI-generated. Where a file is not marked AI-assisted,
that means no such file-level record was found—not that AI assistance did not
occur.

## A. Source code, tests, schemas, and workflows — 24 files

| Exact path | Portion/function/section assessed | Personally authored portions | Documented AI-generated or AI-assisted portions | AI-assisted portions later modified by maintainer | Third-party-derived portions | Unknown provenance and evidence/confidence |
|---|---|---|---|---|---|---|
| `.github/workflows/publish-public-analysis.yml` | Entire workflow: `workflow_dispatch`, `approved-analysis` job, checkout, setup/install, analysis, artifact upload. | No exact portion mapped. Project attestation does not identify this workflow's author. | File-level AI-assisted creation/modification is recorded in `TRIORA_FINAL_SOURCE_PROVENANCE.md`; exact YAML lines and creation-versus-edit split unknown. | No evidence identifying modified lines or reviewer. | External actions are referenced by SHA; their code is not shown as copied. No copied action source confirmed. | Workflow author/lineage, original revisions, and any reused template unknown. **Confidence: medium** that AI assistance occurred at file level; **low** on line-level origin. |
| `.github/workflows/research-adenomyosis.yml` | Entire workflow: triggers, sparse checkout, public test selector, public-input validation. | No exact portion mapped. | File-level AI-assisted creation/modification documented; exact lines unknown. | No evidence of which lines the maintainer later changed. | Pinned external actions are dependencies, not established copied source. | Workflow template/author history and extent of human revision unknown. **Medium** at file level; **low** at portion level. |
| `.github/workflows/research-endometriosis.yml` | Entire workflow: triggers, sparse checkout, tests, public-input validation. | No exact portion mapped. | File-level AI assistance documented; exact lines unknown. | No evidence of later maintainer-edited ranges. | Pinned actions are external dependencies; no copied action source confirmed. | Template and source origin unknown; public similarity search did not compare YAML. **Medium / low**. |
| `.github/workflows/research-pcos.yml` | Entire workflow: triggers, sparse checkout, tests, public-input validation. | No exact portion mapped. | File-level AI assistance documented; exact lines unknown. | No evidence of later maintainer-edited ranges. | Pinned actions are external dependencies; no copied action source confirmed. | Template and source origin unknown; no YAML similarity scan. **Medium / low**. |
| `.github/workflows/research-thyroid.yml` | Entire workflow: triggers, sparse checkout, tests, public-input validation. | No exact portion mapped. | File-level AI assistance documented; exact lines unknown. | No evidence of later maintainer-edited ranges. | Pinned actions are external dependencies; no copied action source confirmed. | Template and source origin unknown; no YAML similarity scan. **Medium / low**. |
| `scripts/build_comparison_report.py` | Entire file; entry point `main()` at line 65. | Broad source-code attestation may cover project code, but no authored function or lines are identified. | File-level AI-assisted creation/modification documented; exact lines unknown. | No before/after source history to identify human edits. | Local dependency-source screen found no qualifying match; no exact external-source comparison. | Which parts were written by the maintainer, AI, or adapted from examples is unknown. **Medium** for AI involvement; **low** for exact origin. |
| `scripts/run_public_analysis.py` | `run_public_analysis()` (line 22) and `main()` (line 97); whole file otherwise. | No function-level personal authorship established; only broad source-code attestation. | File-level AI assistance documented; no line mapping. | No evidence identifying maintainer modifications to AI output. | A 33-token exact overlap with `triora/cli.py` is internal to this project; it does not identify the original author. No dependency match met the local threshold. | Internal block chronology and external-source provenance unknown. **Medium / low**. |
| `scripts/run_synthetic_demo.py` | `_sha256`, `_synthetic_frame`, `_run_category`, `run_synthetic_demo`, `main` (lines 35–215); all functions in file. | No specific function or range attributed to the maintainer. | File-level AI assistance documented; which synthetic fixtures/logic were generated by AI is not recorded. | No evidence identifying maintainer modifications to AI output. | No qualifying local dependency match; no exact public-source match attempted. Standard fixture patterns do not prove copying. | Fixture design origin and human edits unknown at line level. **Medium / low**. |
| `scripts/validate_public_dataset.py` | `_read_metadata` (line 28), `validate_directory` (94), `main` (186); whole file. | No function-level personal authorship established. | File-level AI assistance documented; exact lines unknown. | No evidence identifying maintainer edits. | 31-token overlap with `triora/cli.py` is internal; no external source is established. | Internal-origin and source chronology unknown. **Medium / low**. |
| `tests/test_corrective_regression.py` | Entire test module; functions from `test_synthetic_adenomyosis_row_classification_counts` (line 36) through `test_category_ci_uses_only_public_permitted_dataset_paths` (532). | No individual test or helper attributed to the maintainer. | File-level AI assistance documented; exact generated/modified tests unknown. | No evidence showing which tests the maintainer rewrote. | No third-party test code confirmed; local search was not a public source comparison. | Test provenance, adaptations, and any original human-written test cases unknown. **Medium / low**. |
| `tests/test_ingestion.py` | Entire test module; `_test_catalog`, `_write_test_csv`, `_request`, and tests at lines 85–369. | No helper/test range attributed to the maintainer. | File-level AI assistance documented; exact lines unknown. | No evidence identifying human edits to generated tests. | No third-party test source confirmed; test-framework use is dependency use, not copied source evidence. | Fixture authorship and source of individual cases unknown. **Medium / low**. |
| `tests/test_schema_catalog.py` | `test_category_schema_has_complete_nonoverlapping_roles` at line 12; entire file. | No exact authored portion established. | File-level AI assistance documented; exact lines unknown. | No evidence identifying later maintainer edits. | No copied third-party test source confirmed. | Origin of assertions and schema expectations unknown. **Medium / low**. |
| `tests/test_synthetic_demo.py` | `test_synthetic_demo_covers_all_categories_and_repeats_results` (line 10) and `test_synthetic_demo_does_not_overwrite_existing_output` (31). | No exact test portion established. | File-level AI assistance documented; exact lines unknown. | No evidence identifying maintainer edits. | No copied source confirmed; fixture lineage still needs maintainer confirmation. | Exact human/AI split of both tests unknown. **Medium / low**. |
| `triora/__init__.py` | Entire package initializer; no function/class boundary sufficient to assign authorship. | Broad project attestation only; no exact lines. | File-level AI assistance documented; exact lines unknown. | No evidence of maintainer edits to AI output. | No qualifying dependency similarity match; this is not comprehensive. | Per-line author and origin unknown. **Medium / low**. |
| `triora/__main__.py` | Entire three-line module entry point. | No exact portion established. | File-level AI assistance documented; exact line not attributed. | No evidence of later human modification. | No copied third-party code confirmed; conventional entry-point pattern is not proof of copying. | A short, common entry point cannot be attributed from similarity. **Medium / low**. |
| `triora/analysis.py` | `AnalysisGateError`, `_column_roles`, `_aggregate_statistics`, `_build_report`, `_read_approved_input`, `run_approved_analysis` (lines 32–199); entire file. | No individual callable attributed; broad attestation only. | File-level AI assistance documented; exact callable/lines unknown. | No before/after evidence for maintainer edits. | 41-token overlap with `research_analysis.py` is internal; public searches found common statistical methods, not this source. | Shared block chronology and outside source provenance unknown. **Medium / low**. |
| `triora/cli.py` | `_parser` (line 26), `main` (79), entire CLI implementation. | No exact personal-authorship range established. | File-level AI assistance documented; exact lines unknown. | No evidence showing which portions the maintainer modified. | Internal overlap with the two scripts; no dependency match at local threshold. | Whether common code was authored here first or adapted elsewhere is unknown. **Medium / low**. |
| `triora/config/dataset_schemas.json` | Entire JSON schema catalog; categories/roles/field definitions. | No executable code and no exact personally authored schema fields identified. | File-level AI assistance documented; exact values/fields contributed by AI unknown. | No evidence identifying maintainer modifications to AI-suggested fields. | No external schema source confirmed; source documentation may have informed field names. | Field-by-field origin and rights to any source-specific schema terms unknown. **Medium / low**. |
| `triora/ingestion.py` | `IngestionError`, `IngestionRequest`, `ValidationReport`, `sha256_file`, `load_schema_catalog`, `validate_schema_catalog`, `get_dataset_schema`, `_safe_text`, `_validate_request`, `_read_dataset`, `_normalize_value`, `validate_frame`, `ingest_dataset` (lines 36–432). | No function-level personal authorship established; broad code attestation only. | File-level AI assistance documented; exact functions/lines unknown. | No history records human changes to AI output. | No qualifying match in installed dependency corpus; library API use is not evidence of copied implementation. | Source of each validation rule and exact human/AI division remain uncertain. **Medium / low**. |
| `triora/registry.py` | `utc_now`, `DatasetRegistry` and methods `__init__`, `_connect`, `_initialize`, `record_attempt`, `register_dataset`, `get_dataset`, `list_datasets`, `list_attempts`, `approve_dataset`, `record_run` (lines 14–285). | No method-level personal authorship established. | File-level AI assistance documented; exact method ranges unknown. | No evidence of later maintainer edits. | SQLite use is dependency/API use; no copied database implementation confirmed. | Schema and method provenance/chronology unknown without prior versions. **Medium / low**. |
| `triora/research_analysis.py` | `_numeric_stats`, `_base_row`, `_descriptive_rows`, `_pcos_analysis`, `_thyroid_analysis`, `_bootstrap_median_difference`, `_endometriosis_analysis`, `build_research_analysis` (lines 19–373). | No exact function or lines attributed to maintainer; broad project attestation only. | File-level AI assistance documented; exact statistical code written by AI versus human unknown. | No evidence showing which AI-assisted formulas/code the maintainer later changed. | 41-token internal overlap with `analysis.py`; public searches found common Mann-Whitney/rank-biserial/FDR patterns, not an exact TRIORA match. | Exact origin of algorithms, adaptations, and source-specific rules unresolved. **Medium / low**. |
| `triora/row_classification.py` | `AdenomyosisClassification`, `to_dict`, `_clean_column_names`, `classify_adenomyosis_rows` (lines 12–34 onward); whole file. | No exact personal-authorship range established. | File-level AI assistance documented; exact row-classification rules/lines unknown. | No human-edited range evidenced. | No third-party code confirmed; source-specific classification concepts may derive from dataset review. | Rule provenance and human/AI origin remain unknown; no patient rows should be included. **Medium / low**. |
| `triora/thyroid.py` | `ThyroidParseError`, `parse_thyroid0387`, `generate_thyroid_corrected` (lines 22–92); whole file. | No function-level personal authorship established. | File-level AI assistance documented; exact parser/generator lines unknown. | No evidence of maintainer edits to AI output. | Format conventions may come from an external dataset specification; no copied code confirmed. | Dataset format source, exact code origin, and fixture lineage unresolved. **Medium / low**. |
| `triora/version_stability.py` | `VersionComparison`, `to_dict`, `compare_dataset_versions` (lines 13–33 onward); whole file. | No exact portions attributed. | File-level AI assistance documented; exact lines unknown. | No evidence of later human changes to AI output. | No known third-party code; local scan is not proof of absence. | Function-level authorship and source references unknown. **Medium / low**. |

## B. Documentation, notices, and drafts — 20 files

For documentation, the evidence available is usually file-level creation or
editing history, not section-level diffs. The headings below identify review
scope only; they do not assign authorship to those sections.

| Exact path | Portion/section assessed | Personally authored portions | Documented AI-generated or AI-assisted portions | AI-assisted portions later modified by maintainer | Third-party-derived portions | Unknown provenance and evidence/confidence |
|---|---|---|---|---|---|---|
| `CONTRIBUTING.md` | Entire document: Before opening a change; Validation; Scientific and provenance requirements; Licensing. | No section-level portion mapped; no specific human contribution record. | AI-assisted editing recorded during release preparation; exact lines unknown. | Not documented. No base version available to identify human edits. | No copied prose confirmed; no line-level public-source comparison. | Original author and exact human/AI split unknown. **Medium** that some AI edit occurred; **low** for exact portions. |
| `README.md` | Entire document: What makes TRIORA different; Installation and tests; Synthetic demonstration; Data permissions; Limitations; Actions; License status. | No exact personally written section established. | AI-assisted editing recorded during release preparation; exact lines unknown. | Not documented. | No copied prose confirmed; no full source comparison. | Original authorship and line-level split unknown. **Medium / low**. |
| `LICENSE.draft` | Entire draft, including Apache/MIT comparison and placeholder holder attribution. | No personal legal notice portion established. | Draft created/edited with AI assistance; exact line history not available. | No evidence of maintainer edits by line. | Links to authoritative license pages; no full license text copied into this draft. | Holder identity and all proposed grant terms remain unresolved. **High** that this is a draft; authorship portions unknown. |
| `NOTICE.draft` | Entire non-operative notice assessment. | No exact personally authored portion established. | Draft created/edited with AI assistance; exact line history unavailable. | Not documented. | References third-party dependency terms but includes no confirmed copied source notice. | Whether a final NOTICE is required depends on unresolved code provenance. **High** for AI-assisted draft status; exact split unknown. |
| `THIRD_PARTY_NOTICES.md` | Entire document; package table, `xlrd attribution condition`, distribution rule. | No section-specific personal contribution established. | AI-created/edited as part of dependency audit; file-level record only. | No exact maintainer edits evidenced. | **Yes:** dependency license summaries and attribution text are third-party facts/notice content; those do not establish copied TRIORA code. | Original human prose contribution and precise notice-source mapping not fully recorded. **High** that AI assisted; **medium** on each notice's final completeness. |
| `TRIORA_DATA_GOVERNANCE.md` | Entire document: Source control; Provenance; Population compatibility; Adenomyosis; Public synthetic fixtures. | No exact personal portions identified; project attestation does not map prose. | No file-level AI creation/edit record located in the available history. | Unknown. | No copied prose confirmed; source facts may derive from dataset inspection. | Human/AI origin and permission to disclose aggregate/source-derived details remain unknown. **Low**. |
| `TRIORA_DATASET_LICENSE_AND_PERMISSION_REGISTER.md` | Entire document: permission matrix, evidence requirements, controlled datasets, licensing status, synthetic demo, maintenance. | No exact personal portions identified. | AI-assisted edits recorded during release preparation; exact rows/paragraphs unknown. | Not documented. | Contains statements about external dataset sources/terms, but no owner license text located; source wording not compared. | Dataset facts, original authorship, and disclosure authority remain unresolved. **Medium / low**. |
| `TRIORA_DEPENDENCY_LICENSE_AUDIT.md` | Entire audit: scope, direct/transitive dependency tables, compatibility implications. | No exact personally authored analysis portion mapped. | AI-assisted editing recorded in the release audit; exact prose/ranges unknown. | Not documented. | **Yes:** reports third-party package license names/terms and wheel metadata; citations/obligations require continued verification. | Original source of every table description and changes after initial audit are not line-tracked. **Medium**. |
| `TRIORA_FINAL_PRE_PUBLICATION_REPORT.md` | Entire report: readiness, A/B/C status, rights, testing, blockers, commands. | No personally authored passages established by evidence. | Created by AI assistant for publication preparation; whole report is an AI-generated draft based on supplied evidence. | No subsequent maintainer edits are evidenced in this workspace. | References third-party package/license and repository facts; no copied external prose established. | Statements need maintainer verification; exact external-source provenance of prose not comprehensively checked. **High** that report was AI-created; no legal authorship conclusion. |
| `TRIORA_FINAL_SOURCE_PROVENANCE.md` | Entire report: attestation, AI-assisted source list, private scripts, third-party and license findings. | No personally authored section mapped; contains the maintainer's quoted/recorded attestation. | Created with AI assistance from project evidence; exact section-level split unavailable. | No user edits evidenced after creation. | Summarizes dependency license facts; no copied third-party code identified. | It is a secondary report, not independent proof; line-level source references/history are unavailable. **High** AI-assisted report status. |
| `TRIORA_FIRST_GITHUB_RELEASE_REPORT.md` | Entire historical report, including latest supersession notice and readiness sections. | No exact personally authored passages established. | AI-generated/edited in release preparation; current supersession note was added by assistant. | No maintainer-edited ranges evidenced. | May quote/link external license or dependency material; exact prose/source review incomplete. | Historical report may contain superseded facts and unknown human edits. **High** AI involvement; low section-level attribution. |
| `TRIORA_GITHUB_GOVERNANCE_CHECKLIST.md` | Entire document: verification status; control table; file evidence; release gate. | No exact personal passages established. | No file-specific AI creation/edit evidence located in available session record. | Unknown. | No copied code; generic governance recommendations may reflect standard public practice. | Original author and AI-assistance status unknown; actual GitHub settings remain unverified. **Low**. |
| `TRIORA_LIMITATIONS_AND_RISKS.md` | Entire document: scientific, statistical, governance, and software risks. | No specific personally written sections identified. | AI-assisted editing recorded during release preparation; exact lines unknown. | Not documented. | Includes standard scientific concepts; no copied prose confirmed. | Exact provenance and human revision of each limitation remain unknown. **Medium / low**. |
| `TRIORA_PUBLIC_RELEASE_FILE_MANIFEST.md` | Entire file inventory/classifications and release gates; counts are snapshot-based. | No personally authored section mapped. | Created/updated with AI assistance during prior release tasks; exact current-vs-prior line provenance unavailable. | No maintainer edit range documented. | References external dependency/license evidence; does not embed third-party code. | Inventory is an audit snapshot; authorship boundaries and source-derived wording remain unknown. **High** for AI edits; line split unknown. |
| `TRIORA_REPRODUCIBILITY_GUIDE.md` | Entire document: Environment; Reproduce an analysis; Determinism; Synthetic demo. | No exact personally authored passages established. | AI-assisted editing recorded during release preparation; exact sections/lines unknown. | Not documented. | Standard package/command references; no copied prose confirmed. | Original author and exact human revision unknown. **Medium / low**. |
| `TRIORA_STATISTICAL_METHODS.md` | Entire document: descriptive statistics; Mann-Whitney U; bootstrap; FDR-BH; IQR; AMH/FSH-LH. | No exact personally authored prose/formula explanation established. | AI-assisted editing recorded during release preparation; exact passages unknown. | Not documented. | Statistical method names/formulas are standard concepts; public search found similar patterns, not a copied passage. | Wording, citations, and human verification remain unresolved. **Medium / low**. |
| `TRIORA_TECHNICAL_ARCHITECTURE.md` | Entire document: boundaries; core modules; compatibility; output guarantees. | No exact personally authored section established. | No file-specific AI creation/edit evidence located in the available record. | Unknown. | Names third-party technologies but no source code copied. | Origin and accuracy of architecture claims need maintainer confirmation. **Low**. |
| `docs/github_actions.md` | Entire document: workflow boundary; repository-owner configuration; restrictions. | No exact personal contribution mapped. | AI-assisted editing recorded during release preparation; exact headings/lines unknown. | Not documented. | Refers to GitHub Actions and external actions; does not include their source. | Whether statements match current workflows/settings must be checked; human/AI split unknown. **Medium / low**. |
| `docs/research_ingestion.md` | Entire document: Local environment; Ingest; Approve/analyze; Public inputs/Actions; Reproduce/report issues. | No exact personally authored section established. | AI-assisted editing recorded during release preparation; exact lines unknown. | Not documented. | Mentions external research/data permission concepts; no source text matched. | Source-specific documentation and examples need human verification. **Medium / low**. |
| `docs/scientific_limitations.md` | Entire document: Dataset-level constraints; Statistical interpretation; Synthetic demonstration. | No exact personally authored text mapped. | No file-specific AI assistance record located in available history. | Unknown. | Uses standard scientific concepts; no copied source identified. | Original author, any AI use, and cited evidence are unknown. **Low**. |

## Separately noted private file — outside the 44-file approval set

`notebooks/analysis/adenomyosis_cleaning.py` is not one of the 44 proposed
files and remains C-class/private. Its full 83-line script was inspected
earlier: it reads the local adenomyosis CSV, removes two identifier columns
from one output, writes a cleaned dataset and missingness report, and prints
data-derived summaries. No line-level author/AI provenance record is
available. Its data access/output behavior is independently sufficient to
keep it excluded; this assessment does not change its status or approve it.

## Three totals

The sets below overlap: a file may have documented AI assistance and still
have uncertain human/third-party provenance.

**A. Files with personally authored portions established at file/function/
section granularity from available evidence: 0 of 44.**

The maintainer's broad source-code attestation is recorded, but no exact
portion is mapped to a file/function/section. It is not discarded; it is
classified as project-level attestation only, not a per-file authorship
finding.

**B. Files with documented AI assistance at file level: 40 of 44.**

- **24** source/test/workflow files listed in
  `TRIORA_FINAL_SOURCE_PROVENANCE.md`.
- **16** documentation/draft files with creation or editing recorded in
  release-preparation session history:
  `CONTRIBUTING.md`, `README.md`, `LICENSE.draft`, `NOTICE.draft`,
  `THIRD_PARTY_NOTICES.md`,
  `TRIORA_DATASET_LICENSE_AND_PERMISSION_REGISTER.md`,
  `TRIORA_DEPENDENCY_LICENSE_AUDIT.md`,
  `TRIORA_FINAL_PRE_PUBLICATION_REPORT.md`,
  `TRIORA_FINAL_SOURCE_PROVENANCE.md`,
  `TRIORA_FIRST_GITHUB_RELEASE_REPORT.md`,
  `TRIORA_LIMITATIONS_AND_RISKS.md`,
  `TRIORA_PUBLIC_RELEASE_FILE_MANIFEST.md`,
  `TRIORA_REPRODUCIBILITY_GUIDE.md`,
  `TRIORA_STATISTICAL_METHODS.md`, `docs/github_actions.md`, and
  `docs/research_ingestion.md`.

For all 40, the AI-authored lines and any later maintainer edits are
**unmapped**. The four remaining docs have no per-file AI record located;
their AI status is **unknown**, not “no AI assistance.”

**C. Files with unresolved authorship or provenance at portion-level: 44 of
44.**

This includes all AI-assisted files, since file-level AI involvement does not
identify which content is human-authored, AI-generated, subsequently modified,
or third-party-derived. It also includes the four documents with no
file-specific AI history.

## What would improve the evidence

For each file the maintainer proposes to approve:

1. Identify personally authored functions, classes, paragraphs, or ranges
   from memory or contemporaneous notes; label them as attestation if no
   independent record exists.
2. Identify AI-generated suggestions and any specific human edits, with
   before/after versions if available.
3. Identify copied/adapted snippets, templates, prose, or algorithm
   implementations and provide source URL, license, permission, and
   attribution evidence.
4. Identify any external human contributor and confirm the necessary
   assignment or permission.
5. Record the determination in the maintainer file approval register. Do not
   turn uncertainty into a “no third-party material” claim.

No ownership, publication approval, license authorization, or file-status
change is made by this register.
