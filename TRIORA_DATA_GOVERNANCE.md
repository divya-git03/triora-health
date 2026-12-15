# TRIORA Data Governance

## Source control

Original datasets are immutable. TRIORA hashes source files, records source
paths locally and rejects source hash changes during analysis. Restricted data
must remain in an approved local or controlled environment.

Git ignore rules are a safety net, not publication approval. Public staging
must use a reviewed allowlist. No local source dataset may enter public storage
unless its redistribution rights and privacy status are independently verified.

## Provenance

The registry records:

- Dataset ID and version.
- Disease category.
- Source description.
- Acquisition date.
- Permission status and reference.
- Access scope.
- Schema version.
- SHA-256 source hash.
- Validation and approval status.
- Approver and approval reason.

Permission status and reference are recorded assertions; the registry does
not independently verify redistribution rights. The recorded approver name is
not authenticated by the local registry. Missing documentation is not treated
as permission.

Thyroid unknown-category warnings require explicit acknowledgement before an
approved analysis can run. The registry records the warning codes acknowledged
at approval time. Existing approvals without this record are blocked from
analysis.

## Population compatibility

Datasets must not be merged solely because column names match. Compatibility
requires review of population, units, diagnostic criteria, collection procedures,
variable definitions and missing-data conventions.

## Adenomyosis

The 51-row source contains 30 patient-like candidates, 18 glossary rows and
3 blank rows. Serial presence does not authenticate a patient record.
Only eligible, unambiguous rows enter analysis.

## Public synthetic fixtures

The reproducible software demonstration generates labelled synthetic rows for
all four research categories in a temporary directory. It does not read or
modify original sources. Outputs use a `SYNTHETIC_ONLY_` prefix and explicitly
state that they are not patient data or clinical evidence. Synthetic fixtures
remain permission-unknown and unapproved; the demonstration does not invoke
the production approval or approved-analysis route.
