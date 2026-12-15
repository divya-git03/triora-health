# TRIORA Technical Architecture

## Boundaries

TRIORA separates:

1. Source ingestion and hash verification.
2. Schema validation and row classification.
3. Explicit permission and analysis approval.
4. Disease-specific exploratory analysis.
5. Aggregate report generation.
6. Versioned local registry and run history.

## Core modules

- `triora/ingestion.py`: CSV/XLS/XLSX reads, schema validation and safe rejection.
- `triora/registry.py`: SQLite provenance, approval and run metadata.
- `triora/row_classification.py`: Adenomyosis mixed-row classification.
- `triora/thyroid.py`: Strict thyroid0387 parsing and deterministic generation.
- `triora/research_analysis.py`: Disease-specific exploratory adapters.
- `triora/version_stability.py`: Cross-version comparability summaries.
- `triora/analysis.py`: Approval-gated aggregate output routing.
- `triora/cli.py`: Local ingestion, registry and approval commands.

## Compatibility

`python -m triora` remains the primary compatibility entry point. Legacy scripts
remain available for historical comparison and are not invoked automatically.

## Output guarantees

The approved analysis path excludes identifiers, unvalidated targets and
documented leakage variables. It does not create row-level output or train a
model. Historical and source files are never used as append targets.
