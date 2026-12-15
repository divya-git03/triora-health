# TRIORA Independent Scientific Audit

**Audit mode:** hostile, evidence-based, no assumed clinical validity  
**Implementation:** existing TRIORA project, with a verified remediation for
adenomyosis and PCOS categorical output

## Executive decision

TRIORA is credible as a transparent research-software workflow and not credible
as a clinically validated analytic product. Software verification is strong
for the implemented synthetic and non-clinical paths. Scientific evidence
verification, independent dataset validation, and external clinical
performance validation are incomplete.

## Severity findings

| Severity | Finding | Evidence | Status |
|---|---|---|---|
| CRITICAL | No independent external cohort or prospective external validation establishes clinical validity for any disease area. | Implemented routes are descriptive/exploratory; approved route has no diagnostic metrics or held-out external cohort. | Unresolved |
| CRITICAL | PCOS `PCOS (Y/N)` is not supported as a validated source label or diagnosis field. | Schema marks it `target_unvalidated`; no source data dictionary or diagnostic criteria is verified locally. | Partially mitigated; unresolved |
| HIGH | Thyroid diagnosis/comment codes are not a confirmed disease-label system. | The strict parser preserves the source diagnosis; the schema marks it unvalidated. UCI source page provides an archive with 9172 records and missing values but no independent clinical-validation record. | Unresolved |
| HIGH | Endometriosis stage 0/1 is not independently validated. | Stage schema is unvalidated and the implementation excludes it from descriptive output; the source-specific 0/1 conversion/provenance is not documented. | Unresolved |
| HIGH | Adenomyosis classification is structural, not biological or clinical validation. | `row_classification.py` uses serial/CR/age and column occupancy thresholds. It does not confirm patient identity, diagnosis, consent, or outcomes. | Remediated for data selection; clinical gap unresolved |
| HIGH | Adenomyosis categorical variables were previously coerced through continuous summaries. | `_descriptive_rows` numeric-coerced every passed field. The code now routes schema-categorical fields through `_categorical_frequency_rows`. | Corrected and regression-tested |
| MODERATE | PCOS and generic categorical summaries did not explicitly preserve missing categories. | Generic `_aggregate_statistics` now emits `MISSING`; PCOS uses the new frequency helper with all-row denominator. | Corrected |
| MODERATE | Mann-Whitney rank-biserial effect is not a clinical effect estimate. | Implementation reports a rank-biserial statistic and rank-biserial direction but not distributions, assumptions, or a causal interpretation. | Documentation mitigates; unresolved if used clinically |
| MODERATE | FDR-BH is applied within category-specific comparison lists without preregistration or an established hypothesis family. | It is mathematically implemented but cannot validate model suitability or clinical importance. | Exploratory limitation unresolved |
| MODERATE | Endometriosis bootstrap interval is for median difference, not diagnostic uncertainty or a confidence interval for a population association with stage validity. | `_bootstrap_median_difference` uses fixed seed and 2000 resamples. | Intended scope is documented |
| LOW | Thyroid age limit `0-120` is a software plausibility rule, not a published clinical definition. | Validation is strict for age >120 but does not establish clinical validity. | Documented |
| LOW | No train/validation/test split or held-out predictive performance is implemented. | This is intentionally not a diagnostic model. | Informational |
| INFORMATIONAL | The project does not implement sensitivity, specificity, precision, recall, F1, ROC-AUC, PR-AUC, calibration, or confusion matrices. | `rg` and direct implementation review found no clinical performance metrics. | Not a defect while scope is aggregate/exploratory |

## PCOS audit

**Scientific validity:** The implementation is not a PCOS diagnostic
classification system. The unvalidated target is used only for exploratory
source-label comparisons. Numeric fields such as BMI, Hb, FSH, LH, TSH, prolactin,
follicle counts, and endometrial thickness have plausible biological relevance,
but the project has no source documentation establishing units, sampling
timelines, clinical definitions, or exclusion criteria.

**Feature selection:** BMI and hormonal variables are biologically plausible.
Dual AMH columns are compared without evidence that they are comparable
measurements or repeated measurements. FSH/LH ratio consistency is tested
arithmetically but does not establish endocrine validity.

**Data leakage:** Identifier fields are excluded from disease output.
Unvalidated target and potential leakage fields are excluded only through
schema and name-based checks. The implementation does not establish whether
measurements or derived ratios leaked pre-existing diagnosis information.

**Bias:** No representativeness, sampling, selection, or missingness model is
documented.

**Status:** CRITICAL unresolved target semantics; no external validation.

## Thyroid audit

**Scientific validity:** The parser and category summaries operate on UCI-style
Thyroid Disease data, but diagnosis codes are not converted to established
diagnostic labels. Unknown/absent values are not clinical classifications.

**Missing data:** `?` becomes `pd.NA`, numeric parsing uses coercion, and
thyroid unknown categories become explicit warnings. Known categories,
`MISSING`, and `UNKNOWN` are denominated across all rows. This is an
implemented and tested software correction.

**Bias:** Sample population and clinical setting are not locally documented.
The UCI description reports 9172 instances, missing data, and multiple
databases; it does not establish a validated external clinical cohort.

**Status:** HIGH unresolved diagnosis-label provenance and external validation.

## Endometriosis audit

**Scientific validity:** Age, BMI, cycle length, menarche, and symptoms are
descriptive. Several symptom/CA-125/CRP/family/infertility fields are excluded
as leakage. The stage target remains unvalidated.

**Statistical validity:** Mann-Whitney, rank-biserial effect, FDR-BH, and
bootstrap median differences are internally defined. The implementation does
not establish stage assignment, independence, or population sampling.

**Status:** HIGH unresolved stage validity and external validation.

## Adenomyosis audit

**Scientific validity:** Existing data and outputs are incomplete. The
structural row classifier is not a diagnostic rule.

**Rejection:** Ambiguous rows, duplicate serial numbers, duplicate CR numbers,
and missing required identifiers now fail ingestion. The downstream aggregate
route uses eligible rows only.

**Categorical correction:** Schema-categorical fields are now frequency
summaries with missing counts and all-row denominators, not numeric-coerced
descriptive statistics.

**Status:** HIGH unresolved clinical diagnosis, comparator, and independent
validation.
