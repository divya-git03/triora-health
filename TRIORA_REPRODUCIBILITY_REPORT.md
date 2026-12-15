# TRIORA Reproducibility Report

## Independent clean-environment result

An independent audit recreated a temporary Python 3.12.16 environment and
used `requirements-py312.lock` with offline hash synchronization.

| Command/result | Outcome |
|---|---|
| Lock synchronization | 24 packages installed and hash resolution verified |
| Full suite | 70 passed, 1 skipped |
| Public-CI selection | 67 passed, 1 skipped, 3 deselected |
| Synthetic demo | 4 areas; repeated source/result matches; 18 labelled artifacts |

The skipped XLS test remains unavailable because the fixture is absent from
the environment. The remediation added 2 focused tests, raising the full suite
from 68 to 70 in the final audited run.

## Determinism

- Descriptive calculations derive deterministically from frame values.
- Endometriosis bootstrap uses NumPy seed `20261213` and 2000 iterations.
- Run IDs and timestamps vary and must not be interpreted as output changes.
- Source hash and pandas/Python versions are included in run metadata.

## Reproduction limitations

- Statistical package versions are pinned, but operating-system fonts/images
  and some workbook reader dependencies can differ.
- `restricted_data` tests require authorized local sources.
- The XLS fixture is not available in public CI.
- Repeated synthetic-result SHA comparisons confirm specified result
  stability, not independent scientific validity.

## Synthetic proof boundary

The synthetic demonstration proves only:

- Inputs are generated.
- Ingestion and schema validation route correctly.
- Aggregate outputs and labels are reproducible.
- The genuine approval route is not invoked.

It does not prove clinical validity, population representativeness, or
dataset licensing.
