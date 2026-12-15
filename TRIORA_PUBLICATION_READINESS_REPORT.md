# TRIORA Publication Readiness Report

## Final status

**NOT READY FOR AUTOMATIC PUBLICATION.**

Software/reproducibility work is substantially complete for review, but external
scientific validation and publication authorization remain incomplete.

## Readiness matrix

| Gate | Status | Evidence |
|---|---|---|
| Software verification | PASS with skip | Clean Python 3.12.16: 70 passed, 1 skipped |
| Public-CI-safe verification | PASS with skip | 67 passed, 1 skipped, 3 deselected |
| Reproducibility | PASS for software/synthetic scope | 24 locked packages; four-area synthetic output repeatability |
| Protected-data integrity | PASS | No source/output hash changes observed; no restricted cleaner run |
| Statistical implementation | PASS for implemented exploratory methods | Independent arithmetic checks; no predictive claims |
| Scientific evidence verification | BLOCKED | PCOS/thyroid/endo/adeno clinical targets and cohorts unresolved |
| Independent dataset validation | BLOCKED | No external approved cohort or external clinical run |
| Copyright/licensing | BLOCKED | No active license; rights holder authority not supplied |
| 44-file approval | BLOCKED | Approval fields blank |
| GitHub authentication/ownership | BLOCKED | No GitHub CLI account, remote, or repository evidence |
| Repository security | BLOCKED locally | Branch/environment/security settings cannot be verified |

## Demonstrably private components

- Original and processed datasets.
- Historical and derived research outputs.
- Local registries.
- Notebooks and legacy data-inspection scripts.
- Environments and caches.
- Git metadata.
- Internal audit reports and publication drafts.

## Demonstrably public-eligible components

No file is legally cleared for publication without human file approval and
copyright/license authorization. Technically reviewed candidates include:

- `.gitignore`
- `pytest.ini`
- `requirements.txt`
- `requirements-py312.lock`
- README and technical documentation after final approval.
- Source/test/workflow files after 44-file provenance review.
- Synthetic demo and synthetic tests after AI/provenance approval.

The 44-file register remains blank and publication cannot proceed.
