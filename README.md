# TRIORA

TRIORA is a research-data ingestion, validation, provenance, and exploratory
analysis toolkit for PCOS, thyroid, endometriosis, and adenomyosis datasets.
It is a research workflow, not a diagnostic product.

## What makes TRIORA different

Many general-purpose statistical packages analyze a table supplied by the
analyst. TRIORA additionally makes upstream data-validation and provenance
decisions part of the auditable workflow:

- **Dataset compatibility:** versioned condition-specific schemas declare
  required variables, roles, units/allowed values where known, identifiers,
  unvalidated targets, and potential leakage. Matching column names alone do
  not establish that populations or measurements are comparable.
- **Research validation:** ingestion reports missingness, schema changes,
  invalid values, duplicate rows, repeated identifiers, and condition-specific
  row-classification checks before analysis.
- **Provenance:** source hashes, schema versions, permission status, approvals,
  validation reports, and analysis runs are recorded in a local SQLite registry.
- **Reproducibility:** source immutability is checked, statistical outputs are
  separated from row-level source data, and deterministic methods use explicit
  seeds where applicable.
- **Evidence stability:** version-comparison utilities require compatible
  continuous schemas and report when comparisons are not justified.

These controls make a research process inspectable; they do not prove that a
dataset, measurement, statistical assumption, or scientific conclusion is
valid. TRIORA has no established clinical validation or diagnostic-accuracy
claim.

## Installation and tests

Python 3.12 is used by the GitHub Actions workflows. Direct dependencies are
version-pinned in [requirements.txt](requirements.txt). The
[Python 3.12 lock](requirements-py312.lock) pins all 24 resolved packages and
includes hashes for installation-time verification.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --require-hashes -r requirements-py312.lock
python -m pytest -q tests
```

Regenerate the universal Python 3.12 lock after changing direct requirements:

```powershell
uv pip compile --generate-hashes --universal --python-version 3.12 requirements.txt --output-file requirements-py312.lock
```

The full local suite includes `restricted_data` integrity checks when the
authorized local source files are present. GitHub Actions explicitly excludes
that marker and runs the synthetic/software checks without checking out those
sources.

## Synthetic demonstration

The demo generates clearly labelled synthetic software fixtures for all four
research areas. It exercises ingestion, schema validation, quality reporting,
aggregate statistics, provenance, source/output hashes, and repeated-run
stability without reading the local research datasets or changing historical
outputs. Synthetic fixtures remain permission-unknown and unapproved; the demo
does not invoke the production approval or approved-analysis route.

```powershell
python -m scripts.run_synthetic_demo --output-dir synthetic-demo-output
```

Every generated artifact is prefixed `SYNTHETIC_ONLY_`. The command refuses to
write into a non-empty output directory. Synthetic output is not patient data,
clinical evidence, or an estimate about any population.

## Research data and permissions

Original datasets, processed copies, registries, row-level outputs, and
historical results are local-only by default. See
[TRIORA_DATASET_LICENSE_AND_PERMISSION_REGISTER.md](TRIORA_DATASET_LICENSE_AND_PERMISSION_REGISTER.md)
and [TRIORA_DATA_GOVERNANCE.md](TRIORA_DATA_GOVERNANCE.md). An ignored file is
not thereby approved for publication.

The redistribution permissions for the four local source datasets remain
unverified. Do not copy them into GitHub or `datasets/public-permitted/`.
Public-input support is an explicit opt-in that requires verified permission
metadata and independent privacy review.

## Limitations and scientific use

Read [TRIORA_LIMITATIONS_AND_RISKS.md](TRIORA_LIMITATIONS_AND_RISKS.md) and
[TRIORA_STATISTICAL_METHODS.md](TRIORA_STATISTICAL_METHODS.md) before
interpreting output. Analyses are exploratory, dataset-specific, and limited by
source quality, representativeness, sample size, measurement validity,
missingness, and unresolved target/leakage issues. P-values, intervals, and
aggregate summaries are not clinical validation.

For the independent evidence and release state, read
[TRIORA_INDEPENDENT_SCIENTIFIC_AUDIT.md](TRIORA_INDEPENDENT_SCIENTIFIC_AUDIT.md),
[TRIORA_SCIENTIFIC_EVIDENCE_REGISTRY.md](TRIORA_SCIENTIFIC_EVIDENCE_REGISTRY.md),
and [TRIORA_FINAL_RESEARCH_RELEASE_REPORT.md](TRIORA_FINAL_RESEARCH_RELEASE_REPORT.md).

## GitHub Actions

Repository workflows use hosted runners, read-only repository permissions,
immutable action references, and sparse checkout of code plus explicitly
public-permitted input directories. They must not be configured with restricted
research-data mounts or credentials. See
[docs/github_actions.md](docs/github_actions.md) for workflow scope and
required owner-side settings.

## License status

No effective project license is included. The maintainer has attested to
independent authorship and sole human development, with AI coding assistance.
AI-assisted source files still require file-level review and explicit release
confirmation. `LICENSE.draft` and `NOTICE.draft`, if present, are non-operative
working drafts; do not treat them as grants of permission.
