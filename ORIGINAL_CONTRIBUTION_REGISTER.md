# TRIORA Original Contribution Register

Assessment date: 2026-12-14

## Scope and interpretation

This register records design requirements and research-governance decisions
that are directly evidenced in maintainer-authored conversation messages.
It distinguishes conceptual/design contribution from implementation
authorship. A requirement attributed to the maintainer is not proof of
copyright ownership, novelty, legal protectability, or authorship of
corresponding code.

**Confidence** below describes confidence that the stated requirement appears
in the dated record, not a legal conclusion or independent proof that the
maintainer was the first person to conceive the idea.

## Evidence-backed contribution entries

| ID | Contribution evidenced | Earliest available evidence | Relevant files / functions | AI assistance status | Confidence and unresolved questions |
|---|---|---|---|---|---|
| OC-01 | **Four-disease scope with preservation and separation safeguards.** The maintainer specified PCOS, thyroid, endometriosis, and adenomyosis as distinct research areas; prohibited fabricated/altered observations, automatic outlier deletion, merging the datasets, and unsupported clinical or diagnostic claims; and required original source files to remain unchanged. | Local session `bc0470d6-1982-4714-b42b-07d315ead945`, turn 0, 2026-12-13 12:15:13 UTC. | `TRIORA_DATA_GOVERNANCE.md`; `TRIORA_LIMITATIONS_AND_RISKS.md`; `TRIORA_STATISTICAL_METHODS.md`; `triora/analysis.py` (`run_approved_analysis`); `triora/research_analysis.py` (`build_research_analysis`). | Relevant documents and code have file-level assistant edit records. No line-level human/AI division is available. | **High** that these constraints were explicitly requested. Whether any specific implementation line reflects human authorship remains unresolved. |
| OC-02 | **Condition-specific data-validation agenda.** The maintainer identified PCOS concerns (extreme values, pulse/BP, zero cycle length, duplicate/ambiguous AMH, missingness, duplicates, and categorical variables); thyroid diagnosis-code and target uncertainty; endometriosis stage provenance/leakage; and adenomyosis row-structure/identifier issues. | Same session, turn 0, 2026-12-13 12:15:13 UTC; detailed requirements continue in that message. | `triora/config/dataset_schemas.json`; `triora/research_analysis.py` (`_pcos_analysis`, `_thyroid_analysis`, `_endometriosis_analysis`); `triora/thyroid.py` (`parse_thyroid0387`); legacy scripts remain private. | Assistant edit history exists for package modules. The user-specified validation topics are distinct from the assistant's implementation choices. | **High** for the listed agenda. The scientific correctness of each resolution and exact authorship of code implementing it require separate review. |
| OC-03 | **Automated validation while preserving the existing project.** The maintainer asked for disease-separated workflows, schema/column checks, data-quality and statistical tests, reproducible reports, source-integrity checks, pytest, and versioned outputs, while explicitly rejecting a rebuild, restricted-data upload, and automatic publication. | Same session, turn 2, 2026-12-13 13:59:21 UTC. | `.github/workflows/research-*.yml`; `tests/`; `scripts/validate_public_dataset.py`; `triora/ingestion.py`; `triora/analysis.py`. | Files have assistant edit events; workflow and implementation authorship is not mapped to lines. | **High** that the desired platform behavior was user-specified. Workflow templates, specific CI implementation, and exact code origin remain unverified. |
| OC-04 | **Controlled ingestion and provenance architecture.** The maintainer specified supported tabular formats, category routing, source/version/acquisition/permission metadata, schema validation, identifier/leakage checks, immutable sources, distinct approved runs, and an auditable registry. | Same session, turn 4, 2026-12-13 15:22:24 UTC. | `triora/ingestion.py` (`sha256_file`, `validate_frame`, `ingest_dataset`); `triora/registry.py` (`DatasetRegistry`); `triora/cli.py`; `docs/research_ingestion.md`. | The implementation and documentation have recorded assistant edit events. The wording of the request establishes design intent, not authorship of the module code. | **High** for the requested architecture. Detailed schema fields, database layout, and implementation decisions may have been developed during AI-assisted implementation. |
| OC-05 | **Explicit permission/analysis gates and safe rejection handling.** The maintainer required explicit approval before analysis, no automatic assumption of clinical validity or dataset compatibility, no restricted-data uploads/artifacts, and rejection records without identifiers or sensitive rows. | Same session, turn 4, 2026-12-13 15:22:24 UTC. | `triora/registry.py`; `triora/ingestion.py`; `triora/analysis.py` (`_read_approved_input`, `run_approved_analysis`); `.github/workflows/`; tests. | Assistant edit events exist for the implementation files. No line-level human changes are documented. | **High** for the policy requirement. The exact enforcement behavior is implementation evidence, not proof of who authored the code. |
| OC-06 | **Adenomyosis mixed-row classification requirement.** The maintainer stated the 51/30/18/3 structure and required transparent categories, no “verified patient” inference from a serial alone, exclusion of ambiguous rows, private-safe reasons, and tests. | Same session, turn 7, 2026-12-13 17:26:12 UTC. | `triora/row_classification.py` (`AdenomyosisClassification`, `classify_adenomyosis_rows`); `triora/ingestion.py` (`validate_frame`); `triora/research_analysis.py`; `tests/test_corrective_regression.py`. | Assistant edits to these code/test files are recorded shortly after the requirement. The specific row predicates are not mapped to a human or AI author. | **High** that the requirements were user-specified. **Unresolved** whether the exact 20-field threshold and other predicates were independently devised by the maintainer, AI, or jointly reviewed. |
| OC-07 | **Research-pipeline integration over rebuild.** The maintainer requested corrections to the existing system without deleting legacy scripts, overwriting sources, silently changing methods, or claiming numerical equivalence or clinical validation. | Same session, turns 2, 6, and 7, 2026-12-13. | `triora/research_analysis.py`; `triora/analysis.py`; `TRIORA_TECHNICAL_ARCHITECTURE.md`; `TRIORA_CORRECTIVE_IMPLEMENTATION_REPORT.md`. | Package and reports have assistant edit events. Existing legacy scripts are separate and have no line-level authorship evidence in this record. | **High** for the project constraint. Whether exact adapter choices preserve prior methods has documented unresolved equivalence questions. |
| OC-08 | **Reproducibility and evidence stability.** The maintainer requested source hashes, immutable inputs, versioned runs/artifacts, deterministic reproduction, and transparent compatibility checks before combining datasets. | Same session, turns 2 and 4, 2026-12-13. | `triora/ingestion.py` (`sha256_file`); `triora/registry.py`; `triora/version_stability.py` (`compare_dataset_versions`); `TRIORA_REPRODUCIBILITY_GUIDE.md`. | The listed implementation and documentation have assistant edit records. | **High** for the requested goals. Specific stability metrics and implementation are not established as human-authored. |
| OC-09 | **Synthetic-only demonstration boundary.** The maintainer required a repeatable demonstration across all four areas using clearly labelled synthetic data, with no use of real observations or presentation as clinical evidence and no changes to real-data pipelines. | Local session `16ded715-f5ae-44ef-8794-da8c06c73764`, turn 0, 2026-12-13 23:56:03 UTC. | `scripts/run_synthetic_demo.py` (`_synthetic_frame`, `_run_category`, `run_synthetic_demo`); `tests/test_synthetic_demo.py`; `TRIORA_REPRODUCIBILITY_GUIDE.md`. | Assistant edits to the demo and tests are directly recorded. Specific values and lines are not attributed. | **High** for the boundary and requested scope. The fixture lineage must still be confirmed; this entry does not certify publication approval. |
| OC-10 | **Publication and data-rights separation.** The maintainer required unresolved datasets to remain private, source-code licensing to be evaluated separately, and no publication/commit/push absent the required decisions. | Local session `16ded715-f5ae-44ef-8794-da8c06c73764`, turns 0–6, 2026-12-13 to 2026-12-14. | `TRIORA_DATASET_LICENSE_AND_PERMISSION_REGISTER.md`; `TRIORA_FINAL_SOURCE_PROVENANCE.md`; `TRIORA_MAINTAINER_FILE_APPROVAL_REGISTER.md`; release manifests and reports. | These reports and registers were created or edited with assistant help. | **High** that the release constraints were explicitly recorded. This does not constitute dataset permission, software-license authorization, or file approval. |

## Methods and implementation choices not attributed as original contributions

The existing scripts and current documentation/code contain recognizable
statistical procedures, including descriptive summaries, Mann-Whitney U,
rank-biserial effect sizes, FDR-BH adjustment, bootstrap intervals, and IQR
screens. Some of these are visible in legacy scripts and some in current
modules. The available evidence does not establish who first selected,
implemented, or adapted each method. Standard statistical methods are not
claimed here as original inventions of the maintainer.

Likewise, the following are implementation facts, not authorship findings:

- `triora/analysis.py` routes approved records to analysis and checks source
  integrity.
- `triora/registry.py` stores provenance and approval metadata.
- `triora/row_classification.py` encodes explicit adenomyosis row rules.
- `triora/research_analysis.py` contains condition-specific analysis adapters.
- `triora/version_stability.py` compares compatible dataset versions.

## Strongest supported contribution statement

The strongest demonstrable contribution is the maintainer's **explicit,
condition-specific research-software specification and data-governance
direction**: keep disease datasets separate, preserve observations, prevent
unvalidated targets and claims, require provenance and approval, reject
ambiguous mixed-source rows, and demonstrate the system only with clearly
labelled synthetic data.

This is a supported statement about recorded conceptual/design direction. It
does not identify personally authored source-code portions, establish
exclusive ownership of resulting code, or replace file-level approval.
