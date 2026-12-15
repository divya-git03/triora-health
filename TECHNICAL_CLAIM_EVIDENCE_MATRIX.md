# TRIORA Technical Claim Evidence Matrix

Assessment date: 2026-12-14

## Classification meanings

- **Implemented and tested:** executable behavior is present and a focused
  test directly exercises the relevant behavior.
- **Implemented but insufficiently tested:** code is present, but focused
  tests do not adequately exercise its important contract or edge cases.
- **Partially implemented:** some elements work, while a material part of the
  claim is missing or differs from the intended behavior.
- **Conceptual only:** design intent is documented, but no implementing
  execution path was found.
- **Not established:** available evidence does not establish the claim; this
  includes ownership, authorization, clinical validity, and identity claims
  without suitable evidence.

## Evidence matrix

| Claim | Classification | Evidence inspected / run | Limit or contrary evidence |
|---|---|---|---|
| TRIORA represents four distinct research categories in schema and controlled ingestion. | **Implemented and tested** | Four schema keys in `triora/config/dataset_schemas.json`; category choices in `triora/cli.py`; `test_schema_catalog_covers_four_categories` passed. | This establishes software categories, not four scientifically validated pipelines. |
| The four categories are implemented as fully independent analysis pipelines. | **Partially implemented** | `analysis.py::run_approved_analysis` contains four category route keys and calls `build_research_analysis`; synthetic demo runs all four. | Route keys initially share `_aggregate_statistics`; one shared registry/engine is used. Condition-specific adapters vary in coverage, and the synthetic demo does not establish equivalence to legacy scripts. |
| Different disease datasets are pooled or merged by the controlled analysis route. | **Not established** | Source review shows one registered dataset/version per run and output paths include one category. | No cross-dataset merge implementation was found in the reviewed route; absence in this path is not a claim about every legacy script. |
| Source hash, category/version, schema, permission-status metadata, attempts, and run metadata are recorded. | **Implemented and tested** | `ingest_dataset`, `DatasetRegistry.register_dataset`, `record_attempt`, `record_run`, and analysis reproducibility JSON; hash immutability/rejection tests passed. | Registry is local/mutable and stores a resolved source path. Hashes prove byte consistency relative to a recorded digest, not authenticity or permission. |
| Dataset redistribution or research-use permission is independently verified by the application. | **Not established** | The code accepts `permission_status` and `permission_reference` from `IngestionRequest`; approval checks the status string. | No license/consent document lookup or external authorization verification is implemented. |
| An unapproved version cannot enter `run_approved_analysis`. | **Implemented and tested** | `run_approved_analysis` checks approval status; `test_approval_gates_aggregate_outputs_and_source_is_immutable` passed. | This proves a state gate, not that only a particular authorized human can change the state. |
| Approval is authenticated as a human decision by an authorized reviewer. | **Not established** | CLI requires nonempty `--approver` and `--reason`; registry stores those strings. | No identity authentication, role/permission system, second-person control, or external reviewer verification. Synthetic demo invokes approval itself using a fixed label. |
| Adenomyosis ambiguous rows are identified and excluded/rejected by current controlled code. | **Implemented but insufficiently tested** | Classifier rules; `validate_frame`; `_read_approved_input`; `build_research_analysis`; synthetic and actual-source classification tests passed. | Tests verify classification and fail-closed classifier behavior, but no focused end-to-end test proves an ambiguous source cannot proceed through ingestion, approval, and analysis. Heuristic glossary/CR-number limitations are documented. |
| The 30 structurally eligible adenomyosis rows are verified patient observations. | **Not established** | Code names the category `patient_like`; actual-source test checks only structural counts. | Structural predicates cannot verify patient identity/status or clinical validity. |
| Synthetic data is used by the demo and clearly separated from source datasets. | **Implemented and tested** | `_synthetic_frame` constructs schema-shaped values; temporary source/registry; all output names prefixed `SYNTHETIC_ONLY_`; `clinical_evidence: false`; synthetic tests passed. | It is a software fixture, not representative or clinically calibrated data. The demo auto-approves its fixture. Hash checks cover only specified components, not every artifact. |
| Synthetic demonstration results constitute clinical evidence. | **Not established** | Manifest declares `clinical_evidence: false`; README labels values artificial and not clinical observations. | No clinical validation was performed or claimed by this review. |
| Unvalidated targets are never used by any research-analysis computation. | **Partially implemented** | Generic aggregation excludes target columns; thyroid target fields are not output; endometriosis stage is marked exploratory. | `_pcos_analysis` uses `PCOS (Y/N)` for subgroup comparisons while the schema marks it `target_unvalidated`; endometriosis stage also drives exploratory comparisons. Neither is a diagnostic model, but the blanket “never used” claim is false for current code. |
| Target/leakage controls prevent all clinically or scientifically invalid comparisons. | **Not established** | Schema roles, output exclusions, and selected regression tests are present. | Source target validity, causal structure, residual confounding, representativeness, and other leakage are not established by name-based rules or tests. |
| All schema-declared categorical fields receive categorical-frequency summaries in approved analysis. | **Partially implemented** | Generic `_aggregate_statistics` handles categorical roles; PCOS adapter emits selected categorical frequencies. | Specialized results replace generic results. Thyroid adapter omits categorical fields; adenomyosis adapter sends categorical fields through numeric coercion (synthetic probe: `parity` n=0). |
| The software has demonstrated clinical validity or diagnostic accuracy for PCOS, thyroid, endometriosis, or adenomyosis. | **Not established** | No clinical validation or diagnostic performance evidence was inspected or generated. | The tests are software-behavior checks on synthetic fixtures and limited source parsing/classification; they are not clinical validation. |
| The maintainer personally authored the implementation of each mapped contribution. | **Not established** | Historical user requirements establish design intent; prior authorship register found no exact source-file portions mapped. | Assistant file-edit records exist; no line-level human/AI history, source-control lineage, or independent authorship evidence establishes implementation authorship. |

## Current demonstration boundary

An independent technical reviewer can currently reproduce:

- four-category schema/routing and the synthetic-only demo;
- source hash checks, pending-to-approved state transition, and blocking of
  unapproved analysis using temporary fixtures;
- source-byte preservation in the ingestion test;
- adenomyosis structural classification and actual local 30/18/3 counts,
  including source-hash preservation in the test;
- synthetic repeated-run result hashes and output-directory non-overwrite.

The reviewer cannot use these demonstrations to establish permission,
authorized human identity, patient status, clinical validity, target validity,
full legacy equivalence, or line-level code authorship.

## Verification limits

The focused test run used Python 3.13.7 and passed 16 selected tests. It was
not a full suite or Python 3.12 revalidation. The attached legacy cleaning
script was inspected but not run. No dataset or historical result was
modified, no publication approval was changed, and no commit or push was
created.
