# Legacy Adenomyosis Cleaner Safety Report

## Decision

**Corrected and tested on synthetic fixtures.** No original source or
historical output was processed.

## Observed unsafe behavior

Before remediation, `notebooks/analysis/adenomyosis_cleaning.py` executed its
read/clean/write workflow at module import and when run as a script. It selected
rows solely when `serial no.` was nonmissing, did not reject duplicate serial
or clinical-reference numbers, created `datasets/processed/` automatically,
and wrote fixed filenames without refusing existing outputs or checking the
source hash. **The prior cleaner was inspected but never executed.**

## Corrective implementation

The module is now side-effect-free on import. Its
`clean_adenomyosis_source(source_path, output_path, missing_report_path)`
function:

1. Requires an existing source and two explicit, distinct output paths.
2. Refuses an output equal to the source, an existing output, or a missing
   output parent; it does not create directories.
3. Hashes the source before reading and checks it again before and after
   writing.
4. Uses the shared adenomyosis row classifier; it rejects ambiguous records,
   duplicate serials, duplicate CR numbers, and empty eligible sets.
5. Writes only eligible records, removes the two identifiers from the derived
   data, and creates the missing-value report at the explicit destination.
6. Uses exclusive file creation and removes only files created by the current
   operation if writing fails.

The CLI has no implicit source or output defaults:

```powershell
python -m notebooks.analysis.adenomyosis_cleaning `
  --source <explicit-source-file> `
  --output <new-derived-file> `
  --missing-report <new-missing-report-file>
```

This command was not run against any real dataset.

## Synthetic verification

Tests use temporary synthetic rows only. They confirm:

- One structurally eligible row survives while glossary and blank rows do not.
- Identifier columns are absent from derived analysis data.
- Ambiguous rows and repeated serial or CR numbers fail before output creation.
- In-place writes, overwrites, and implicit directory creation are refused.
- The synthetic source SHA-256 remains unchanged.

The module is imported in tests after removing its former top-level I/O. Tests
call the safe function with temporary paths; they do not invoke the cleaner
CLI or point it at the research source.

## Remaining limitations

The shared classifier identifies **patient-like** rows from structural fields;
it does not authenticate individuals or validate clinical status. Any use of
the new CLI on a real source still requires permission, human review of
classification assumptions, and an explicit destination approved for derived
data.
