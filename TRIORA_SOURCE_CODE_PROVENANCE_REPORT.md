# TRIORA Source Code Provenance Report

Audit date: 2026-12-14

## Conclusion

The repository does not establish who owns the proposed TRIORA source files
or who has authority to license them. No project `LICENSE`, `AUTHORS`,
`CONTRIBUTORS`, `NOTICE`, `COPYING`, or `CITATION` file was found. The
repository has no commit history or remote from which to establish file
origins. The files are untracked in the current worktree.

The local session history records Copilot-assisted creation or modification
of multiple project files, including the synthetic demonstration. This is
useful process provenance only; it does not establish a human author, an
assignment of rights, contributor authority, or permission to distribute
the resulting files.

## Proposed software-file inventory

The paths below are the software, test, workflow, schema, and visualization
files placed in the human-review section of
`TRIORA_PUBLIC_RELEASE_FILE_MANIFEST.md`.

| Proposed file | Available provenance evidence | Copyright / author notice | Rights status |
|---|---|---|---|
| `.github/workflows/publish-public-analysis.yml` | Copilot-assisted workflow edits are recorded in prior local session history. | No project author or copyright notice found in the prior source scan. | Human confirmation required. |
| `.github/workflows/research-adenomyosis.yml` | Copilot-assisted workflow edits are recorded in prior local session history. | No project author or copyright notice found in the prior source scan. | Human confirmation required. |
| `.github/workflows/research-endometriosis.yml` | Copilot-assisted workflow edits are recorded in prior local session history. | No project author or copyright notice found in the prior source scan. | Human confirmation required. |
| `.github/workflows/research-pcos.yml` | Copilot-assisted workflow edits are recorded in prior local session history. | No project author or copyright notice found in the prior source scan. | Human confirmation required. |
| `.github/workflows/research-thyroid.yml` | Copilot-assisted workflow edits are recorded in prior local session history. | No project author or copyright notice found in the prior source scan. | Human confirmation required. |
| `scripts/build_comparison_report.py` | Copilot-assisted project changes are recorded in prior local session history; original human authorship is not documented. | No project author or copyright notice found in the prior source scan. | Human confirmation required. |
| `scripts/run_public_analysis.py` | Copilot-assisted project changes are recorded in prior local session history; original human authorship is not documented. | No project author or copyright notice found in the prior source scan. | Human confirmation required. |
| `scripts/run_synthetic_demo.py` | Added during the Copilot-assisted release-preparation work. | No project author or copyright notice found in the prior source scan. | Human confirmation required. |
| `scripts/validate_public_dataset.py` | Copilot-assisted project changes are recorded in prior local session history; original human authorship is not documented. | No project author or copyright notice found in the prior source scan. | Human confirmation required. |
| `tests/test_corrective_regression.py` | Earlier tests and later Copilot-assisted modifications are recorded in local session history. | No project author or copyright notice found in the prior source scan. | Human confirmation required. |
| `tests/test_ingestion.py` | Copilot-assisted project changes are recorded in prior local session history; original human authorship is not documented. | No project author or copyright notice found in the prior source scan. | Human confirmation required. |
| `tests/test_schema_catalog.py` | Copilot-assisted project changes are recorded in prior local session history; original human authorship is not documented. | No project author or copyright notice found in the prior source scan. | Human confirmation required. |
| `tests/test_synthetic_demo.py` | Added during the Copilot-assisted release-preparation work. | No project author or copyright notice found in the prior source scan. | Human confirmation required. |
| `triora/__init__.py` | Package implementation work is recorded in prior Copilot-assisted session history. | No project author or copyright notice found in the prior source scan. | Human confirmation required. |
| `triora/__main__.py` | Package implementation work is recorded in prior Copilot-assisted session history. | No project author or copyright notice found in the prior source scan. | Human confirmation required. |
| `triora/analysis.py` | Package implementation work is recorded in prior Copilot-assisted session history. | No project author or copyright notice found in the prior source scan. | Human confirmation required. |
| `triora/cli.py` | Package implementation work is recorded in prior Copilot-assisted session history. | No project author or copyright notice found in the prior source scan. | Human confirmation required. |
| `triora/config/dataset_schemas.json` | Schema work is recorded in prior Copilot-assisted session history. | No project author or copyright notice found in the prior source scan. | Human confirmation required. |
| `triora/ingestion.py` | Package implementation work is recorded in prior Copilot-assisted session history. | No project author or copyright notice found in the prior source scan. | Human confirmation required. |
| `triora/registry.py` | Package implementation and later connection-lifecycle changes are recorded in prior Copilot-assisted session history. | No project author or copyright notice found in the prior source scan. | Human confirmation required. |
| `triora/research_analysis.py` | Package implementation work is recorded in prior Copilot-assisted session history. | No project author or copyright notice found in the prior source scan. | Human confirmation required. |
| `triora/row_classification.py` | Package implementation work is recorded in prior Copilot-assisted session history. | No project author or copyright notice found in the prior source scan. | Human confirmation required. |
| `triora/thyroid.py` | Package implementation work is recorded in prior Copilot-assisted session history. | No project author or copyright notice found in the prior source scan. | Human confirmation required. |
| `triora/version_stability.py` | Package implementation work is recorded in prior Copilot-assisted session history. | No project author or copyright notice found in the prior source scan. | Human confirmation required. |
| `visualizations/notebooks/analysis/endometriosis_visualization.py` | No reliable author or origin record was found. | No project author or copyright notice found in the prior source scan. | Human confirmation required; keep generated visualization files private. |

## Third-party code and external components

The prior source scan found no explicit copied-code attribution, upstream
project notice, SPDX header, or license header in the proposed source files.
That is not proof that no code was copied, adapted, generated from another
source, or contributed by another person. No source-to-upstream comparison or
complete contributor review is documented.

The workflows reference third-party GitHub Actions by immutable commit
references; these references are dependencies, not proof that the action
implementation was copied into TRIORA. Python package dependencies are
recorded separately in `TRIORA_DEPENDENCY_LICENSE_AUDIT.md`. Any locally
copied or modified dependency code remains an open provenance question.

## Ownership questions requiring a human answer

1. Who authored each pre-existing research script and package file, and who
   owns the associated copyright?
2. Did any contributor, employer, university, hospital, funder, or research
   sponsor obtain rights or impose publication restrictions?
3. Were written contributor permissions or assignments obtained for all
   human contributions?
4. Was any code copied or adapted from an upstream repository, publication,
   tutorial, generated template, or employer/institution codebase?
5. Who can authorize the release of Copilot-assisted source and documentation
   in this repository?
6. Which public software license, if any, is authorized after those questions
   are resolved?

No ownership, contributor authority, employer/funder rights, or third-party
code permissions are inferred in this report. Do not add a `LICENSE` or
represent the software as open source until the questions above are answered
and documented.
