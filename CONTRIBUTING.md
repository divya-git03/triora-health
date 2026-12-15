# Contributing to TRIORA

Contributions must preserve research-data protections and must not imply
clinical validation.

## Before opening a change

- Never add original, restricted, patient-level, or source-derived data,
  registries, credentials, or historical outputs.
- Use synthetic fixtures with explicit `SYNTHETIC-ONLY` or `TEST-ONLY` labels.
  Synthetic values must not resemble claims about actual patients or a
  population.
- Do not add a dataset under `datasets/public-permitted/` without documented,
  verifiable redistribution permission and privacy review.
- Do not add third-party or copied code without recording its source and
  applicable license for maintainer review.
- Keep original analysis pipelines and historical outputs unchanged unless a
  separately approved change explicitly targets them.

## Validation

Create an isolated Python environment and run:

```powershell
python -m pip install --require-hashes -r requirements-py312.lock
python -m pytest -q tests
python -m scripts.run_synthetic_demo --output-dir synthetic-demo-output
```

The checked-in Python 3.12 lock file is generated from `requirements.txt`
using uv. Regenerate it with the command in `README.md` and review the complete
lock diff whenever direct requirements change.

Tests marked `restricted_data` read local source files only when available;
public Actions excludes that marker and never checks those files out.

The synthetic demo requires a new or empty output directory. Review every file
in the diff and verify that no source data, generated patient-like output,
registry, local path, secret, or unlicensed material is included.

## Scientific and provenance requirements

Changes to schemas or statistical methods should include focused tests and
documentation of the variable definitions, assumptions, exclusion rules,
uncertainty, and limitations. Preserve source hashes and ensure repeat runs do
not overwrite historical results. Dataset permission and schema compatibility
must be considered separately: a valid schema is not redistribution permission.

## Licensing

The repository does not yet have an effective software license. The maintainer
has attested to sole human authorship and use of AI coding assistance. Review
each AI-assisted source file and record its provenance before releasing it.
Do not treat `LICENSE.draft` or `NOTICE.draft` as operative, and do not add a
standard `LICENSE` until the explicit release gate is complete.
