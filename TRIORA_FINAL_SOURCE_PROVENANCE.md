# TRIORA Final Source Provenance

Review date: 2026-12-14

## Maintainer attestation

The maintainer stated on 2026-12-14 that TRIORA was independently developed,
that they are the sole human source-code developer, that it was not developed
under a college, employer, or institutional project, and that there are no
other human code contributors. The maintainer also disclosed use of AI coding
assistance and stated that the original research datasets belong to separate
sources and are not theirs to redistribute.

This is a maintainer-provided attestation, not a conclusion independently
verified from repository history. The current repository has no usable commit
history or remote to establish file-by-file authorship. The attestation
addresses human contributors and institutional ownership; it does not by
itself establish the origin of each AI-assisted suggestion or rule out copied
third-party snippets.

## Source-file findings

The earlier release-preparation sessions and current working-tree inventory
record Copilot-assisted creation or modification of the following proposed
public code. These files have no per-file author, copyright, SPDX, or
upstream-source notice. They require the maintainer's explicit file-level
review and approval before release:

### AI-assisted proposed source, tests, and workflows

- `.github/workflows/publish-public-analysis.yml`
- `.github/workflows/research-adenomyosis.yml`
- `.github/workflows/research-endometriosis.yml`
- `.github/workflows/research-pcos.yml`
- `.github/workflows/research-thyroid.yml`
- `scripts/build_comparison_report.py`
- `scripts/run_public_analysis.py`
- `scripts/run_synthetic_demo.py`
- `scripts/validate_public_dataset.py`
- `tests/test_corrective_regression.py`
- `tests/test_ingestion.py`
- `tests/test_schema_catalog.py`
- `tests/test_synthetic_demo.py`
- `triora/__init__.py`
- `triora/__main__.py`
- `triora/analysis.py`
- `triora/cli.py`
- `triora/config/dataset_schemas.json`
- `triora/ingestion.py`
- `triora/registry.py`
- `triora/research_analysis.py`
- `triora/row_classification.py`
- `triora/thyroid.py`
- `triora/version_stability.py`

The AI-assisted files implement or configure core release functionality;
reviewing only the synthetic demonstration is not sufficient. Confirm each
file, its intended license, and that no suggestion reproduces code or text
from an incompatible third-party source.

### Maintainer-attested original code retained privately

The following legacy, exploratory, or data-specific source files are not on
the public allowlist. The maintainer's sole-developer attestation supports
human authorship, but their behavior and data access require them to remain
private:

- `04_fix_thyroid.py`
- `Untitled-1.py`
- `Untitled-1.py.before_thyroid_fix.bak`
- `Untitled-2.py`
- `prepare_triora_final_validation.py`
- `inspect_datasets.py/inspect_datasets.py`
- `notebooks/analysis/adenomyosis_cleaning.py`
- `notebooks/analysis/adenomyosis_eda.py`
- `notebooks/analysis/adenomyosis_followup_audit.py`
- `notebooks/analysis/endometriosis_analysis.py`
- `notebooks/analysis/parameter_audit.py`
- `notebooks/analysis/analysis/pcos_validation.py`
- `notebooks/analysis/analysis/notebooks/analysis/adenomyosis_inspection.py`
- `notebooks/analysis/analysis/notebooks/analysis/pcos_group_comparison.py`
- `notebooks/analysis/analysis/notebooks/analysis/notebooks/analysis/analysis/pcos_statistical_tests.py`
- `notebooks/analysis/analysis/notebooks/analysis/notebooks/analysis/analysis/notebooks/analysis/thyroid_dataset_inspection.py`
- `notebooks/analysis/analysis/notebooks/analysis/notebooks/analysis/analysis/notebooks/analysis/notebooks/analysis/thyroid_visualizations.py`
- `visualizations/notebooks/analysis/endometriosis_visualization.py`

In particular, `notebooks/analysis/adenomyosis_cleaning.py` reads
`datasets/adenomyosis data file 1.csv`, writes to `datasets/processed/`, and
prints data-derived counts and summaries. The endometriosis visualization
script reads `datasets/endometriosis_data.csv` and writes plots and summaries.
They must not be published with the restricted sources or generated outputs.

## Third-party code and notices

A source scan of the proposed code found no copyright/SPDX/author header,
copied-code attribution, or upstream-source citation. No known copied
third-party source file was identified in the reviewed tree. This is not a
source-to-source similarity analysis and does not prove that no snippet was
copied or adapted. No dependency source is intentionally vendored; Python
packages and GitHub Actions are separate dependencies referenced by manifests
or immutable action revisions.

The dependency wheel license findings and redistribution obligations are
recorded in `TRIORA_DEPENDENCY_LICENSE_AUDIT.md` and summarized in
`THIRD_PARTY_NOTICES.md`. Those licenses do not cover TRIORA. If any source
code, font, or other dependency asset is later found to be copied into TRIORA,
its provenance, license compatibility, attribution, and redistribution terms
must be reviewed before that file is included.

## Copyright and licensing evidence

- The reviewed source files contain no existing copyright or SPDX headers.
- No active `LICENSE`, `NOTICE`, `AUTHORS`, `CONTRIBUTORS`, `COPYING`, or
  `CITATION` file is present.
- No copyright holder name or preferred legal attribution name was supplied
  for use in a license notice.
- No employer, institution, funder, or other human contributor claim was
  reported by the maintainer; these are recorded as maintainer statements,
  not repository-derived proof.
- The four source datasets are separately owned and are not included in the
  proposed code license or public release.

## Release gate

Before moving AI-assisted code from B to A in the file manifest, the
maintainer must explicitly confirm that they reviewed each path listed above,
approve its inclusion and licensing, and have no known third-party copied
code requiring separate treatment. The final proposed Apache-2.0 and NOTICE
drafts remain non-operative until that confirmation and the copyright-holder
attribution are supplied.
