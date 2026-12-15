# Updated Personal Authorship and Provenance Register

Assessment date: 2026-12-14

## Update and scope

This document supplements, rather than overwrites,
`PERSONAL_AUTHORSHIP_AND_PROVENANCE_REGISTER.md`. It preserves the previous
44-file scope and every existing publication/approval status. No file was
approved, rejected, staged, or reclassified by this update.

Newly reviewed evidence includes dated maintainer requirements, local
`session_files` records of assistant `apply_patch` events, current project
reports, code comments, legacy scripts, and file-system timestamps. The
maintainer's statements about independent development, sole human authorship,
no institutional project, and no other human contributors remain
**attestations**, not independently verified file-level evidence.

## Evidence rules

- A maintainer prompt is direct evidence that the requirement was stated by
  the maintainer in the available conversation record. It is not evidence that
  the corresponding source-code line was written by the maintainer.
- A `session_files` `apply_patch` event is evidence that the assistant edited
  or created the named file in that session. The index does not expose patch
  contents, exact edited lines, or subsequent human changes. Its timestamps
  do not consistently follow the corresponding user-message timestamps, so
  they are not used to sequence edits relative to requirements.
- A current implementation or comment establishes that a design is present
  in the current tree, not who originated it.
- File-system timestamps are weak chronology only and do not establish
  authorship.
- A lack of a detected third-party match is not proof of originality.

## Updated totals

| Measure | Updated finding | Interpretation |
|---|---:|---|
| Files with personally authored source-code or documentation portions mapped to exact functions, sections, or line ranges by available evidence | **0 of 44** | The dated prompts establish user-specified design requirements, but do not map authored source-file portions. |
| Files with file-level AI assistance documented in the available evidence | **43 of 44** | 24 source/test/workflow files and 19 documentation/notice/draft files have assistant edit or creation evidence. Exact AI-generated ranges remain unmapped. |
| Files with unresolved portion-level authorship or provenance | **44 of 44** | No file has a sufficiently complete history to separate human-authored, AI-generated, later human-modified, and third-party-derived portions. |

The earlier register's count of **40** documented AI-assisted files is
superseded by this expanded history review. Three additional documentation
files have direct assistant edit events in the available local session data:
`TRIORA_DATA_GOVERNANCE.md`, `TRIORA_TECHNICAL_ARCHITECTURE.md`, and
`TRIORA_GITHUB_GOVERNANCE_CHECKLIST.md`. The remaining file,
`docs/scientific_limitations.md`, has no file-specific assistant edit event in
the inspected session records; its AI status is **unknown**, not established
as human-only.

## File-by-file update for the 44-file review scope

For every entry below:

- No exact human-authored portion or later maintainer edit is mapped.
- No exact third-party-derived portion is established by the available
  evidence; this is not a finding that none exists.
- Any documented assistant event indicates file-level involvement, not
  authorship of every current line.
- Existing approval checkboxes and release classifications are unchanged.

### Source code, tests, schemas, and workflows — 24 files

| Exact path | New authorship/provenance evidence | Current portion-level conclusion |
|---|---|---|
| `.github/workflows/publish-public-analysis.yml` | Assistant edit event recorded in the later release-preparation session. | AI-assisted file; exact YAML-origin/template lineage and human edits unknown. |
| `.github/workflows/research-adenomyosis.yml` | Assistant edit events recorded during initial and corrective workflow work. | AI-assisted file; exact lines and external template use unknown. |
| `.github/workflows/research-endometriosis.yml` | Assistant edit events recorded during initial and corrective workflow work. | AI-assisted file; exact lines and external template use unknown. |
| `.github/workflows/research-pcos.yml` | Assistant edit events recorded during initial and corrective workflow work. | AI-assisted file; exact lines and external template use unknown. |
| `.github/workflows/research-thyroid.yml` | Assistant edit events recorded during initial and corrective workflow work. | AI-assisted file; exact lines and external template use unknown. |
| `scripts/build_comparison_report.py` | Assistant edit event recorded during version-stability/reporting work. | AI-assisted file; exact code and any later human changes unknown. |
| `scripts/run_public_analysis.py` | Assistant edit event recorded during initial workflow work. | AI-assisted file; exact code and any later human changes unknown. |
| `scripts/run_synthetic_demo.py` | Assistant creation/edit event recorded in the same session turn as the synthetic-demo request. | AI-assisted file; no line-level assignment of generated fixture code or later edits. |
| `scripts/validate_public_dataset.py` | Assistant edit event recorded during initial ingestion/workflow work. | AI-assisted file; exact code and any later human changes unknown. |
| `tests/test_corrective_regression.py` | Assistant edit event recorded during corrective regression work. | AI-assisted file; assertions' human/AI origin and fixture lineage are unmapped. |
| `tests/test_ingestion.py` | Assistant edit events recorded during ingestion and release-preparation work. | AI-assisted file; exact test portions and later human edits unknown. |
| `tests/test_schema_catalog.py` | Assistant edit event recorded during initial ingestion work. | AI-assisted file; exact test portions and later human edits unknown. |
| `tests/test_synthetic_demo.py` | Assistant creation/edit event recorded with the synthetic demo. | AI-assisted file; exact assertions and fixture lineage are unmapped. |
| `triora/__init__.py` | Assistant edit events recorded during initial and corrective package work. | AI-assisted file; exact exported-code authorship and later human changes unknown. |
| `triora/__main__.py` | Assistant edit event recorded during initial package work. | AI-assisted file; exact entry-point authorship unknown. |
| `triora/analysis.py` | Assistant edit events recorded during initial and corrective analysis work. | AI-assisted file; exact authored portions and later human changes unknown. |
| `triora/cli.py` | Assistant edit event recorded during initial package work. | AI-assisted file; exact authored portions and later human changes unknown. |
| `triora/config/dataset_schemas.json` | Assistant edit event recorded during initial schema work. | AI-assisted file; field-source lineage and any later human curation unknown. |
| `triora/ingestion.py` | Assistant edit events recorded during initial and corrective ingestion work. | AI-assisted file; exact authored portions and later human changes unknown. |
| `triora/registry.py` | Assistant edit events recorded during initial and later release-preparation work. | AI-assisted file; exact authored portions and later human changes unknown. |
| `triora/research_analysis.py` | Assistant edit event recorded during corrective analysis work. | AI-assisted file; method-selection, code, and later human-review boundaries unknown. |
| `triora/row_classification.py` | Assistant edit event is indexed to the same session turn as the maintainer's explicit classification requirements. | AI-assisted file; the event timestamps do not establish which came first; detailed rule predicates' origin and human review remain unresolved. |
| `triora/thyroid.py` | Assistant edit event recorded during corrective parser work. | AI-assisted file; exact parsing-rule authorship and later human edits unknown. |
| `triora/version_stability.py` | Assistant edit event recorded during version-comparison work. | AI-assisted file; exact design/code authorship and later human edits unknown. |

### Documentation, notices, and drafts — 20 files

| Exact path | New authorship/provenance evidence | Current portion-level conclusion |
|---|---|---|
| `CONTRIBUTING.md` | Assistant edit event recorded during release-preparation work. | AI-assisted file; exact human/AI text boundaries unknown. |
| `README.md` | Assistant edit events recorded during release preparation. | AI-assisted file; exact human/AI text boundaries and later edits unknown. |
| `LICENSE.draft` | Assistant creation event recorded for a non-operative draft. | AI-generated/assisted draft; legal attribution and authorization remain unresolved. |
| `NOTICE.draft` | Assistant creation event recorded for a non-operative draft. | AI-generated/assisted draft; final notice requirements remain unresolved. |
| `THIRD_PARTY_NOTICES.md` | Assistant creation/edit event recorded during dependency review. | AI-assisted file; notices require source/license verification; exact prose boundaries unknown. |
| `TRIORA_DATA_GOVERNANCE.md` | Assistant edit events recorded during corrective/release work. | AI-assisted file; exact text provenance and human revisions unknown. |
| `TRIORA_DATASET_LICENSE_AND_PERMISSION_REGISTER.md` | Assistant edit events recorded during release preparation. | AI-assisted file; dataset-rights facts require documentary confirmation. |
| `TRIORA_DEPENDENCY_LICENSE_AUDIT.md` | Assistant creation/edit event recorded during dependency review. | AI-assisted file; package evidence must be verified independently; exact prose boundaries unknown. |
| `TRIORA_FINAL_PRE_PUBLICATION_REPORT.md` | Assistant creation/edit event recorded during release preparation. | AI-assisted report; exact prose boundaries and historical assertions are not authorship evidence. |
| `TRIORA_FINAL_SOURCE_PROVENANCE.md` | Assistant creation/edit event recorded during source review. | AI-assisted report; maintainer statements in it remain attestations. |
| `TRIORA_FIRST_GITHUB_RELEASE_REPORT.md` | Assistant creation/edit event recorded during release preparation. | AI-assisted report; historical and point-in-time claims are not independently preserved source history. |
| `TRIORA_GITHUB_GOVERNANCE_CHECKLIST.md` | Direct assistant edit event recorded in the session history, newly counted here. | AI-assisted file; actual GitHub settings remain unverified and exact text boundaries unknown. |
| `TRIORA_LIMITATIONS_AND_RISKS.md` | Assistant edit event recorded during release preparation. | AI-assisted file; scientific statements and exact text boundaries require maintainer review. |
| `TRIORA_PUBLIC_RELEASE_FILE_MANIFEST.md` | Assistant creation/edit events recorded during release audits. | AI-assisted file; inventory and classifications are snapshots, not approvals. |
| `TRIORA_REPRODUCIBILITY_GUIDE.md` | Assistant edit event recorded during release preparation. | AI-assisted file; exact human/AI text boundaries unknown. |
| `TRIORA_STATISTICAL_METHODS.md` | Assistant edit event recorded during methods documentation work. | AI-assisted file; method explanations and claims need scientific review. |
| `TRIORA_TECHNICAL_ARCHITECTURE.md` | Direct assistant edit event recorded during architecture/reporting work, newly counted here. | AI-assisted file; the architecture document does not establish who originated each design decision. |
| `docs/github_actions.md` | Assistant edit event recorded during release-preparation work. | AI-assisted file; exact text provenance and GitHub-setting claims need review. |
| `docs/research_ingestion.md` | Assistant edit events recorded during initial and later documentation work. | AI-assisted file; exact text provenance and examples need review. |
| `docs/scientific_limitations.md` | No file-specific assistant edit event found in the inspected session records. | AI assistance and human authorship both remain unknown; absence of an event is not proof of human-only origin. |

## Portion-level AI/human classification

### AI-generated portions

Assistant file creation/edit events are recorded for 43 files. The available
`session_files` index does not preserve the actual patch content needed to
identify which exact lines were newly generated or altered. Therefore, no
line range is labeled “entirely AI-generated” in this register.

### AI-assisted drafts

The release reports, governance documents, README/CONTRIBUTING updates,
dependency notices, and license drafts have file-level assistant edit/create
records. They are properly classified as AI-assisted at file level. The
record does not distinguish an initial AI draft from an AI-assisted human
draft for each paragraph.

### Human modifications and human-authored portions

No before/after source-control history, edit annotations, or contemporaneous
file-level notes identify specific human-modified or human-authored portions
within the 44 files. The maintainer's dated requirements and attestations are
human-authored conversation content, not mappings to code or documentation
lines.

### Third-party-derived portions

The existing provenance/similarity reports identify no confirmed copied
third-party source file, but also state that the screening is limited and
cannot prove originality. No exact third-party-derived source range is
established here. Any code, text, template, or algorithm adapted from an
external source remains to be identified and sourced by the maintainer.

## What this reconstruction adds

The dated user messages establish specific maintainer-originated design
requirements and research-governance direction. The strongest examples are
the four-disease safeguards, controlled ingestion and approval model,
adenomyosis ambiguity rejection requirements, and synthetic-only
demonstration boundary; see `ORIGINAL_CONTRIBUTION_REGISTER.md`.

These findings do **not** change the earlier conclusion that no exact
personally authored source-file portions have been mapped. Conceptual
specification and implementation authorship are separate questions.

## Approval and release status

This update makes no file approval decision. Keep the 44 approval fields in
`TRIORA_MAINTAINER_FILE_APPROVAL_REGISTER.md` as recorded by the maintainer.
The existing public manifest is a separate point-in-time classification; this
document does not reconcile or change it. Datasets, derived outputs, local
registries, legacy data scripts, and restricted files remain outside this
authorship register's public-release scope.
