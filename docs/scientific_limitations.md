# Scientific limitations and interpretation

TRIORA provides data-ingestion controls and exploratory statistical summaries.
It is not a clinical decision support system and has not established clinical
validity, diagnostic accuracy, or patient benefit.

## Dataset-level constraints

The locally present PCOS, thyroid, endometriosis, and adenomyosis datasets have
unverified redistribution permissions. Their source, population, consent,
de-identification, representativeness, and measurement validity must be
reviewed independently. Schema conformance does not validate any of these
properties.

Condition-specific limitations include unresolved PCOS AMH provenance,
unvalidated thyroid diagnosis/comment codes, uncertain endometriosis stage
validity and potential target leakage, and an incomplete adenomyosis source
without a validated comparison group or outcome.

## Statistical interpretation

Small samples, tied ranks, missing data, selection bias, measurement error,
multiple comparisons, and model/assumption choices can materially affect
results. Bootstrap intervals describe resampling variability under the chosen
data and procedure; they do not describe clinical uncertainty. Statistical
significance does not establish clinical importance or causality. Summaries
from non-comparable datasets must not be pooled or compared solely because
their columns share names.

## Synthetic demonstration

The included demo generates deterministic, labelled software fixtures to test
the workflow. The values are invented, are not patient observations, and must
not be interpreted as evidence about any condition or population. Its
reproducibility result establishes only that specified software outputs match
for those synthetic inputs and environment.

For detailed project risks and method definitions, see
[TRIORA_LIMITATIONS_AND_RISKS.md](../TRIORA_LIMITATIONS_AND_RISKS.md) and
[TRIORA_STATISTICAL_METHODS.md](../TRIORA_STATISTICAL_METHODS.md).
