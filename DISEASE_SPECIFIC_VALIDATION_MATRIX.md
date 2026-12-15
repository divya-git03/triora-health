# Disease-Specific Validation Matrix

| Research area | Implemented behavior | Tests/evidence | Status and limitations |
|---|---|---|---|
| PCOS | `PCOS (Y/N)` remains a `target_unvalidated` source field. Group comparisons are labelled exploratory and describe neutral source labels `0` and `1`; identifiers and the target are not emitted as summary variables. | Synthetic comparison test checks the exploratory marker, direction, median difference, and effect size. Schema notes document unverified semantics. | **Partially corrected.** Source provenance, coding criteria, and clinical meaning remain unverified. No clinical-group interpretation is supported. |
| Thyroid | Continuous summaries are retained. Every schema-categorical field now emits category counts and percentages, including zero-count allowed categories, `MISSING`, and `UNKNOWN`. Percentages use all rows. Unrecognized values remain unchanged and are not mapped to a known category. | Synthetic mixed-value test covers known, unknown, missing, and zero-count categories. Ingestion/approval test verifies warning acknowledgement persistence, analysis blocking without acknowledgement, output denominators, and source hash stability. Non-thyroid invalid categories remain hard failures. | **Corrected and tested.** This is data-quality reporting, not validation of thyroid diagnoses or clinical categories. |
| Endometriosis | Existing exploratory stage comparisons and leakage exclusions were not changed. Stage validity and target leakage remain unresolved. | Existing corrective regression test verifies the exploratory comparison direction, interval shape, and exclusion of stage/biomarker leakage fields. The synthetic demonstration exercises the category's ingestion and analysis adapter. | **Implemented but insufficiently tested scientifically.** Software fixtures do not validate the source data, stage criteria, or clinical interpretation. |
| Adenomyosis | Ingestion classifies patient-like, glossary, blank, and ambiguous rows. Ambiguous records and duplicate serial/CR values fail closed. Downstream analysis receives eligible rows only. | Synthetic CSV end-to-end tests cover ingestion, classification, rejection reasons, approval gate, downstream output, identifier exclusion, and unchanged source hashes. Separate cleaner tests cover explicit outputs and fail-closed cases. | **Corrected and tested on synthetic fixtures.** “Patient-like” is a structural classification, not authentication or clinical verification. No real cleaner run was performed. |

## Cross-area synthetic demonstration

The standalone demo exercises PCOS, thyroid, endometriosis, and adenomyosis
using generated fixtures. It uses `permission_status=unknown`, keeps registry
approval pending, avoids the production approval/approved-analysis route, and
labels outputs `SYNTHETIC_ONLY_`. Repeated runs matched their generated-source
and statistical-result hashes. The output explicitly states that it is not
clinical evidence.

## Overall conclusion

The software behavior for thyroid category accounting and adenomyosis
fail-closed processing is demonstrable to a technical reviewer using synthetic
fixtures. PCOS remains exploratory because source-label semantics are
unresolved. No row in this matrix establishes clinical validity, diagnostic
accuracy, or redistribution permission.
