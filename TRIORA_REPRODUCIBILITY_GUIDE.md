# TRIORA Reproducibility Guide

## Environment

Install the exact, hash-verified Python 3.12 dependency resolution in an
isolated environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --require-hashes -r requirements-py312.lock
python -m pytest -q tests
```

The lock was generated with uv from `requirements.txt` using a universal
Python 3.12 resolution. To regenerate after changing direct requirements:

```powershell
uv pip compile --generate-hashes --universal --python-version 3.12 requirements.txt --output-file requirements-py312.lock
```

Review the changed pins and hashes, then run the test suites from a clean
environment before accepting a lock update.

## Reproduce an analysis

1. Obtain the exact approved source in an authorized environment.
2. Verify the source SHA-256 against the local registry.
3. Verify the category, schema version and acquisition record.
4. Run ingestion and explicit approval.
5. Run `python -m triora run --dataset-id <id> --version <version>`.
6. Preserve the generated `reproducibility.json` and statistical CSV.

Do not copy restricted row-level data or registry files into GitHub.

## Determinism

Descriptive, Mann-Whitney and FDR-BH calculations are deterministic for the
declared inputs and versions. Bootstrap median differences use an explicit seed.
Run IDs and execution timestamps vary but should not affect statistical values.

## Synthetic software demonstration

Run the four-category demonstration without reading local research datasets:

```powershell
python -m scripts.run_synthetic_demo --output-dir synthetic-demo-output
```

The command generates temporary synthetic inputs, validates them against the
condition schemas, runs the disease-specific adapters in a separate,
non-approved demonstration path, and compares source and statistical-result
hashes across two independent runs. It records no permission or maintainer
approval and does not invoke the production approved-analysis route. Output
files are prefixed `SYNTHETIC_ONLY_`; they are not clinical observations or
evidence. The output directory must be new or empty to prevent overwrites.
