# TRIORA Limitations and Risks

## Scientific limitations

- The synthetic demonstration is a software fixture only and provides no
  clinical evidence about any patient group or condition.
- No dataset is clinically validated merely by this software.
- Thyroid diagnosis codes are not confirmed disease labels.
- PCOS source-label semantics and classification criteria are unverified;
  group comparisons remain neutral-label exploratory analyses.
- Unknown thyroid categories are counted separately from known categories and
  missing values, but schema acceptance is not evidence that the values are
  clinically meaningful.
- Endometriosis stage validity and target leakage remain unresolved.
- PCOS AMH provenance remains unresolved.
- Adenomyosis is an incomplete descriptive source with no validated comparison
  group or outcome label.

## Statistical risks

- Small samples and tied ranks require cautious interpretation.
- Bootstrap intervals describe resampling uncertainty, not clinical uncertainty.
- P-values and confidence intervals do not establish clinical importance.
- Multiple-comparison correction does not validate data suitability.

## Governance risks

- Approval metadata is only as reliable as the approver and local registry
  controls.
- The registry does not authenticate local approver identity or independently
  verify the permission status/reference supplied for a dataset.
- Public permission status requires verifiable redistribution evidence.
- GitHub environment reviewer settings cannot be proven from repository files
  alone.

## Software risks

- Legacy numerical equivalence may differ and has not been independently
  established.
- The Python 3.12 lock pins and hashes the tested 24-package resolution.
  `requirements.txt` remains the direct-dependency source; future changes
  require lock regeneration and revalidation.
- XLS support depends on installed Excel readers and can require sheet selection.
