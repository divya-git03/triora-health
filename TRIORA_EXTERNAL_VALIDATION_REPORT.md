# TRIORA External Validation Report

## Overall status

**Independent external clinical validation: NOT ESTABLISHED.**

Software verification and synthetic demonstrations do not substitute for
external cohorts, clinical adjudication, or diagnostic-performance studies.

## Candidate datasets

| Area | Candidate source | Availability | License/permission evidence found | Suitability | Gap |
|---|---|---|---|---|---|
| PCOS | No sufficiently characterized independent cohort was resolved. Public Kaggle datasets were not considered licensed or clinically validated evidence without owner terms and clinical provenance. | Unknown candidate | Not verified | Unknown | No independent participant count, inclusion criteria, diagnosis adjudication, or external license/provenance record. |
| Thyroid | UCI `Thyroid Disease`, DOI `10.24432/C5D010`, locally represented archive family. | Public UCI archive | UCI page states CC BY 4.0 | Suitable for software parsing, category, and reproducibility testing | It does not establish clinical external validity; exact local file identity and archive split require provenance verification; no independent trained held-out clinical cohort was run. |
| Endometriosis | GEO/gene-expression datasets can contain endometriosis samples, but no candidate was selected for this audit. | Public repositories may exist | Repository and study terms vary | Potential molecular research only; not automatically adequate for stage diagnosis or clinical severity | No participant-level licensed external cohort, no confirmed stage adjudication, and no independent validation run. |
| Adenomyosis | No independently licensed patient-level cohort was identified. MUSA articles define ultrasound terminology but do not provide a cleared external dataset. | Consensus literature; dataset uncertain | DOI `10.1002/uog.24786` for revised MUSA definitions | Potential imaging terminology/reference; not sufficient as an outcome-validation cohort | No histologic/reference standard, external cohort, clinical access record, or permission. |

## Repositories not used

No candidate dataset was downloaded or ingested. No external cohort was used
to claim clinical performance. Synthetic data was not used as external
validation.

## Minimum external validation program

For each disease:

1. Predeclare the clinical question and target.
2. Obtain a separately acquired, independently adjudicated cohort.
3. Document inclusion/exclusion, sampling frame, site, age/sex distribution,
   missingness, and label provenance.
4. Freeze the software and schema before analysis.
5. Predefine descriptive and statistical endpoints.
6. Use held-out or prospective data, not reused training data.
7. Report sensitivity, specificity, predictive values, ROC-AUC/PR-AUC,
   calibration, confusion matrices, confidence intervals, and subgroup
   uncertainty where a predictive model is being evaluated.
8. Publish the permission, license, de-identification, and reproducibility
   record.
