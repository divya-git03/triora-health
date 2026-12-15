# TRIORA Scientific Method Validation Report

Assessment date: 2026-12-14

## Scope

This report inspects the implemented scientific routines and focused tests. It
does not validate clinical utility, representativeness, diagnostic accuracy,
causality, or equivalence with every historical analysis. All comparisons are
exploratory unless separately validated by domain experts and suitable
reference data.

## Executed verification

Focused tests on Python 3.13.7:

- Category, approval, provenance, integrity, adenomyosis, PCOS, thyroid,
  endometriosis, and synthetic-demo selection: **14 passed**.
- Actual thyroid parser/age-validation and non-overwrite tests:
  **2 passed**.
- Total: **16 passed, 0 skipped**.

The actual adenomyosis test verifies source bytes are unchanged around its
read. The actual thyroid tests write only into pytest temporary directories.
No tests or probes in this review wrote to source datasets or historical
research outputs. This is not a full test suite or Python 3.12 revalidation.

## Method-by-method findings

| Area | Implemented behavior observed | Test evidence | Scientific status / limits |
|---|---|---|---|
| Schema roles and four categories | The catalog defines distinct schemas for PCOS, thyroid, endometriosis, and adenomyosis; roles include identifier, target, continuous, categorical, ordinal, and potential leakage. | `test_schema_catalog_covers_four_categories` passed; synthetic demo covers all four. | Category/schema mechanics are demonstrated. Schema correctness and suitability still require domain/source review. |
| Descriptive summaries | Generic aggregation computes n, missingness, mean, sample SD, median, IQR, min/max for continuous/count columns and frequencies for categorical columns. | Approval-flow test asserts synthetic aggregate output and source immutability. | The generic route handles roles, but disease adapters can replace its output; see thyroid and adenomyosis findings below. |
| PCOS descriptive and IQR checks | `_pcos_analysis` emits continuous summaries, selected categorical frequencies, and 1.5-IQR flag counts. It does not delete flagged observations. | `test_pcos_disease_analysis_uses_numeric_fields_and_retains_no_ids` passed. | The test checks selected variable names/identifier exclusion but does not establish full source-data scientific validity or IQR output behavior. |
| PCOS AMH difference and FSH/LH consistency | AMH columns are paired by row and summarized as column 2 minus column 1; FSH/LH consistency is the absolute reported-minus-calculated difference, excluding zero denominators. | Source implementation inspected; the selected PCOS test contains synthetic AMH/ratio fields but does not assert these results. | Implemented but insufficiently tested. Paired provenance/meaning of AMH columns is unresolved; this is not independent validation. |
| PCOS group comparisons | If `PCOS (Y/N)` exists, `_pcos_analysis` groups rows by 0/1, performs two-sided Mann-Whitney comparisons on selected continuous variables, computes group-1-minus-group-0 rank-biserial effect, and applies FDR-BH. | A synthetic runtime probe produced an exploratory pulse-rate comparison. Existing `test_pcos_disease_analysis_uses_numeric_fields_and_retains_no_ids` does not assert that this grouping occurs or that the unvalidated target is excluded from grouping. | Scientifically material mismatch: the schema labels `PCOS (Y/N)` `target_unvalidated`, but the specialized routine uses it as a group label. Results must not be represented as validated case/control evidence. Code inspection/runtime evidence establish behavior; validity of the target does not. |
| Thyroid source parsing and age checks | `parse_thyroid0387` parses the strict source layout, records age anomalies, and corrected generation refuses to overwrite an existing output. Thyroid analysis summarizes age and laboratory variables; diagnosis/comment fields are not output as analysis variables. | The two actual-thyroid-source tests passed: expected 9,172 parsed rows and 4 anomalous ages; repeat generation and non-overwrite are checked. Synthetic target-exclusion test also passed. | Parser behavior is tested against the available source. Diagnosis codes remain unvalidated; they are not evidence of confirmed thyroid disease. |
| Thyroid categorical variables | Schema-driven generic aggregation can tabulate categorical fields, but `_thyroid_analysis` returns only age and selected lab summaries. `run_approved_analysis` replaces the generic results when the specialized result is nonempty. | Synthetic runtime probe confirmed `sex` appears in generic aggregation but not in specialized thyroid results. No test asserts thyroid categorical coverage. | Partially implemented relative to the documented categorical-frequency method. |
| Endometriosis grouping, leakage, and intervals | `_endometriosis_analysis` uses `Endometriosis_Stage` to form exploratory stage 0/1 groups; excludes stage itself and declared symptom/biomarker leakage variables from the comparison outputs; uses two-sided Mann-Whitney, stage-1-minus-stage-0 rank-biserial, deterministic 2,000-resample percentile bootstrap CI, and FDR-BH. | `test_endometriosis_stage_and_leakage_are_excluded_and_ci_is_aligned` and `test_endometriosis_bootstrap_is_stage1_minus_stage0_direction` passed. | Behavior is exploratory and stage validity remains unresolved. The stage is not emitted as a feature, but is used as the stratification label. The tests check selected direction/output behavior, not bootstrap coverage or clinical validity. |
| Adenomyosis mixed rows | `classify_adenomyosis_rows` distinguishes blank, glossary, patient-like, ambiguous, and duplicate-serial records; ingestion and approved-analysis paths reject ambiguous/duplicate cases. | Four selected tests passed, including actual-source counts of 30/18/3 and synthetic ambiguous/duplicate cases. | Classification is structurally auditable, not patient verification. The exact heuristic needs source/domain review and additional integration tests. |
| Adenomyosis statistical summaries | `build_research_analysis` applies `_numeric_stats` to a list containing both measurements and categorical fields. Numeric coercion makes values such as categorical `parity` yield n=0, while the result is still labelled `descriptive_continuous`. | A synthetic runtime probe showed `parity` had n=0 in specialized output, while generic role-aware aggregation produced categorical rows. No test checks this output shape. | Partially implemented and a material method/output defect. Because the specialized output replaces generic output, categorical summaries are lost from the approved run. |
| Multiple comparisons | PCOS and endometriosis routines use `statsmodels.stats.multitest.multipletests(..., method="fdr_bh")` over their respective comparison rows. | Code inspected; focused tests do not independently assert adjusted p-values or family membership. | Implemented but insufficiently tested. Adjustment does not validate target labels or make results clinically meaningful. |
| Synthetic-data reproducibility | The demo creates synthetic rows, runs all four categories twice, compares source hashes, validation reports, and statistical-result hashes, and labels all outputs synthetic/non-clinical. | Two synthetic demo tests passed. | Demonstrates software behavior, not statistical calibration, clinical evidence, or human approval. Hash comparison does not cover every output artifact. |

## Execution-path method issue: specialized results replace generic results

`analysis.py::run_approved_analysis` first computes
`_aggregate_statistics`. It then calls
`research_analysis.py::build_research_analysis`; when that result is nonempty,
it replaces the generic results. The condition-specific implementations
therefore determine the final CSV:

- **PCOS:** uses the unvalidated `PCOS (Y/N)` column for exploratory
  stratification, despite the schema role and general language that
  unvalidated targets are excluded.
- **Thyroid:** returns age/lab summaries but omits schema-declared categorical
  frequencies that the generic aggregator would produce.
- **Adenomyosis:** emits numeric-descriptive rows for categorical fields,
  often with n=0, instead of the categorical frequencies available in the
  generic aggregator.
- **Endometriosis:** uses unvalidated stage only as an explicitly exploratory
  grouping variable and excludes configured leakage variables from output.

These are observed implementation behaviors, not inferred clinical
interpretations.

## Statistical interpretation

- Mann-Whitney U compares rank distributions; interpreting it as a location
  or median shift requires additional distribution-shape assumptions.
- Rank-biserial direction is explicitly coded for the named group ordering.
- The bootstrap interval is a percentile interval for the median difference,
  not a diagnostic interval, causal effect, or clinical threshold.
- FDR-BH controls a declared family under its statistical assumptions; it
  does not remedy invalid labels, confounding, selection bias, or leakage.
- IQR flags are descriptive and retain the original observations.
- No source observations are synthesized by the real-data adapters.

## Required follow-up before making stronger method claims

1. Resolve the scientific status and permissible use of the PCOS group label;
   until then, do not interpret its comparison results as validated
   case/control evidence.
2. Decide whether thyroid categorical summaries are part of the promised
   analysis output and whether adenomyosis categorical variables need
   frequencies rather than numeric coercion.
3. Add end-to-end tests that exercise the approved-analysis route for
   ambiguous adenomyosis input and verify rejection before outputs are
   written.
4. Add result-level tests for AMH/FSH-LH calculations, PCOS and endometriosis
   FDR-BH outputs, and IQR-only flagging. Independently validate bootstrap
   interval behavior beyond direction on a small synthetic example.
5. Compare the reviewed adapters with preserved legacy outputs only through
   a controlled, permissioned process; no numerical equivalence is
   established by this report.

No clinical validity, diagnostic accuracy, or patient-level conclusion is
established.
