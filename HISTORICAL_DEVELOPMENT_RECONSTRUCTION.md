# TRIORA Historical Development Reconstruction

Assessment date: 2026-12-14

## Purpose and evidence standard

This reconstruction uses available project documentation, local conversation
history, assistant file-edit records, current source comments, legacy scripts,
and file-system timestamps. It distinguishes:

- **Maintainer-specified design intent:** requirements written by the
  maintainer in conversation history.
- **Implementation evidence:** current code, tests, reports, and recorded
  assistant file edits.
- **Authorship evidence:** evidence identifying who wrote particular code or
  prose. The available record does not map human or AI authorship to exact
  lines.

The maintainer's independent-development and sole-human-developer statements
remain maintainer attestations. This document neither independently verifies
those statements nor determines legal ownership, novelty, or copyrightability.

## Reconstructed chronology

Maintainer-message times below are UTC from the local conversation store.
Session IDs are included so the source records can be distinguished; they are
not public GitHub references. The `session_files.first_seen_at` times do not
consistently follow the corresponding message timestamps (in several cases a
file event is timestamped before the user message for that turn). Those event
times are therefore not used to establish fine-grained chronology; the
file-level assistant edit records are used only as evidence of AI assistance.

| Date/time (UTC) | Evidence | What it establishes | What it does not establish |
|---|---|---|---|
| 2026-12-13 12:15:13 | Local session `bc0470d6-1982-4714-b42b-07d315ead945`, turn 0 | The maintainer specified four separate research areas and safeguards: preserve original observations, do not synthesize or automatically delete outliers, distinguish categorical variables, avoid clinical/diagnostic claims, and investigate condition-specific concerns. | Who wrote the earlier scripts, dataset definitions, or source-code lines. |
| 2026-12-13 13:59:21 | Same session, turn 2 | The maintainer requested an automated, disease-separated validation platform built on the existing project, with tests, reproducible reports, schema checks, integrity checks, versioned artifacts, and no restricted-data upload or automatic publication. | That every workflow or implementation detail was designed or written by the maintainer. |
| 2026-12-13 15:22:24 | Same session, turn 4 | The maintainer specified controlled ingestion, dataset provenance and permission metadata, validation before analysis, explicit approval, immutable inputs, a versioned registry, separate analysis runs, safe rejection logs, and a protected local boundary for restricted data. | The authorship of the resulting code or the legal status of any dataset. |
| 2026-12-13 16:57:54 | Same session, turn 6 | The maintainer requested an independent implementation audit against the original research pipelines and condition-specific behaviors. | Independent authorship of the audit or of earlier implementation. |
| 2026-12-13 17:26:12 | Same session, turn 7 | The maintainer required auditable classification of a 51-row adenomyosis workbook (30 patient-like, 18 glossary, 3 blank), rejection of ambiguous rows, no inference of verified patient status from a serial alone, and regression tests. | Who first proposed the detailed classification predicates subsequently used in code. |
| Same session, turn 7; timestamp order unresolved | Local `session_files` records | Assistant `apply_patch` events are recorded for `triora/row_classification.py`, `triora/ingestion.py`, `triora/analysis.py`, `triora/thyroid.py`, `triora/research_analysis.py`, several workflows, and `tests/test_corrective_regression.py`. | Which lines were new, retained, or later edited by the maintainer; exact timing relative to the user message; `session_files` records file-level events, not patch contents. |
| Same session, turn 8; timestamp order unresolved | Local `session_files` records | Assistant edits are recorded for `triora/version_stability.py`, `scripts/build_comparison_report.py`, and several governance, architecture, methods, reproducibility, and limitations documents. | Exact human/AI text boundaries, exact timing relative to the user message, or whether every current line remains as first drafted. |
| 2026-12-13 18:21–18:31 | Same session, turns 9–10 | The maintainer requested a final security/data-governance audit and then release preparation, with private data/output exclusions, ignored-file checks, source integrity, and no commit or push. | That a repository setting or external GitHub control was actually enabled. |
| 2026-12-13 23:56 | Local session `16ded715-f5ae-44ef-8794-da8c06c73764`, turn 0 | The maintainer required a reproducible, clearly labelled synthetic demonstration for PCOS, thyroid, endometriosis, and adenomyosis, without changing real-data pipelines or presenting synthetic results as clinical evidence. | Who authored particular synthetic fixture values or code lines. |
| Same later session, turn 0; timestamp order unresolved | Local `session_files` records | Assistant edits are recorded for the synthetic demo and test, workflows, documentation, and `triora/registry.py`. | Exact patch content, exact timing relative to the user message, or the extent of subsequent human changes. |
| 2026-12-14 00:27–00:59 | Same later session, turns 1–2 | The maintainer requested dependency/license review, Python compatibility work, and later attested to independent development, sole human source-code development, no institutional project, no other human code contributors, and AI coding assistance. The statements are explicitly an attestation, not repository-derived proof. | File-level human authorship, legal authority to license every file, or third-party snippet provenance. |
| 2026-12-14 04:01–04:09 | Same later session, turns 4–6 | The maintainer requested an actionable 44-file approval register and portion-level provenance assessment, and explicitly instructed that the attestation not be treated as independent proof. | Any approval of the 44 files; approval checkboxes remain a separate human decision. |

### Legacy and earlier implementation evidence

The following legacy files were inspected as historical artifacts:

- `Untitled-1.py` and `Untitled-1.py.before_thyroid_fix.bak` contain an
  earlier broad four-dataset experiment.
- `04_fix_thyroid.py` contains a thyroid parser that extracts source record
  identifiers for internal processing, removes them from its corrected CSV,
  and writes a research output.
- `notebooks/analysis/adenomyosis_cleaning.py` retains rows with a serial
  number, removes two identifier columns from a derived file, and writes a
  cleaned dataset and missingness report.
- `notebooks/analysis/endometriosis_analysis.py` contains descriptive and
  group-comparison code, including Mann-Whitney U and FDR-BH operations.

These artifacts show that data-specific scripts and analytical routines
existed in the working tree. Their code, datasets, and outputs remain private.
They do not establish who authored their lines or whether they were adapted
from an external source. The adenomyosis script's serial-only retention rule
also differs from the later requested fail-closed classification; it is
historical behavior, not evidence that the later rule originated with a
particular person.

### File-system timestamps

The observed local `CreationTime`/`LastWriteTime` metadata places several
legacy scripts earlier on 2026-12-13 than the current package modules, and
places package modules and corrective tests on that same date. This is weak
chronological evidence only: the timestamps are mutable, their timezone and
OneDrive synchronization effects are not independently verified, and they do
not identify an author. No commit history was available to establish
content-addressed versions or human edits.

## Design and implementation evolution

1. **Existing research scripts and datasets:** the project began with
   condition-specific scripts and data-specific cleaning/analysis artifacts.
   The available evidence does not establish their author at a function or
   line level.
2. **Research safeguards made explicit:** the maintainer's first recorded
   requirements articulated preservation, separation of disease datasets,
   cautious variable typing, unresolved-target handling, and limits on
   clinical interpretation.
3. **Governed software layer requested:** the maintainer specified an
   automated validation platform and then a modular ingestion/registry flow
   with permission metadata, source hashes, explicit approval, safe logs,
   and separate analysis runs.
4. **Audit-led corrections:** an audit reported gaps between generic
   validation and the original disease pipelines. The maintainer requested
   explicit corrections, including adenomyosis mixed-row handling and
   disease-specific tests. Assistant edit records then show changes across
   modules and regression tests.
5. **Reproducibility and comparison reporting:** subsequent files implement
   version comparison, deterministic methods, and reporting. User messages
   requested reproducibility, provenance, and versioned artifacts; exact
   algorithm or report-design authorship is not mapped.
6. **Synthetic demonstration and release governance:** the maintainer
   explicitly required labelled synthetic examples, no clinical-evidence
   interpretation, and continued separation of restricted data. The demo
   implementation and its tests have recorded assistant edit events.

## Test-development history

The records establish that tests were requested and later added or edited,
not who authored each assertion:

- The original platform request explicitly requested pytest coverage,
  schema/data-quality checks, and source-integrity checks.
- `tests/test_ingestion.py` and `tests/test_schema_catalog.py` have recorded
  assistant edit events during the initial ingestion implementation.
- `tests/test_corrective_regression.py` has a recorded assistant edit event
  during corrective work.
- `tests/test_synthetic_demo.py` has a recorded assistant edit event during
  synthetic-demo work.
- Historical reports record successive test runs, including 52 passed and
  1 skipped in the later Python 3.12 environment. These are historical
  reported results, not tests rerun for this reconstruction.

The test files may encode maintainer-requested safeguards, but their exact
human-authored, AI-generated, or later-human-edited portions are not
recoverable from the available file-level edit index.

## Authorship conclusions and limits

- The strongest contemporaneous evidence of the maintainer's contribution is
  the dated set of detailed design and scientific-governance requirements in
  conversation history.
- Those messages establish that the requirements were explicitly specified
  by the maintainer in this record. They do not prove that the underlying
  ideas were novel, first conceived then, or legally protectable.
- Assistant file-edit records establish AI assistance at file level for
  many current files. They do not prove that an entire file was generated by
  AI or identify later maintainer modifications.
- Current reports and code comments document design decisions and behavior,
  but are not independent provenance or authorship records.
- No line-level source-control history, original design specification with
  authorship metadata, or before/after patches sufficient to map human and AI
  contributions were available.

No source code, datasets, historical outputs, or file approvals were changed
as part of this reconstruction.
