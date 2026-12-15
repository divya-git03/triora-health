# TRIORA Independent Implementation and Research Pipeline Audit

Audit date: 2026-12-13

Scope: independent read-only audit of the controlled ingestion implementation,
existing research scripts and datasets, tests, and GitHub Actions workflows.
No source dataset or existing generated output was modified.

## Executive summary

The implementation provides a real local ingestion and governance boundary:
CSV and spreadsheet readers exist, provenance and source SHA-256 values are
recorded in SQLite, the execution path checks approval and source integrity,
public inputs are checked for identifiers, and aggregate-only output is
implemented. The implementation is **not ready** to replace or claim to integrate
the original four research pipelines.

The primary defects are scientific rather than synthetic:

1. **Critical:** The shared engine does not reproduce the original statistical
   and data-preparation analyses. It provides only schema-driven descriptive
   summaries and categorical frequencies.
2. **Critical:** Adenomyosis ingestion would ingest all 51 source rows and
   would not enforce the existing 30-patient cleaning rule or exclude 21
   non-patient/blank/glossary rows.
3. **High:** GitHub Actions references third-party actions by mutable tags
   instead of immutable commit SHAs.
4. **High:** Thyroid ingestion has no age plausibility rule for the confirmed
   age maximum anomaly of 65526 in the corrected file.
5. **High:** There is no independent implementation of Mann-Whitney tests,
   bootstrap median-difference intervals, rank-biserial effect sizes, FDR-BH
   adjustment, or endometriosis group comparisons in the new engine.

## 1. Verified implementation inventory

### Code present

| Area | Evidence |
|---|---|
| Schema catalog | `triora/config/dataset_schemas.json` |
| Registry | `triora/registry.py` |
| CSV/XLS/XLSX ingestion | `triora/ingestion.py` |
| Hash/provenance validation | `triora/ingestion.py`, `triora/registry.py` |
| Approval gate | `triora/registry.py`, `triora/analysis.py` |
| Aggregate analyzer | `triora/analysis.py` |
| CLI | `triora/cli.py`, `triora/__main__.py` |
| Public CI validator | `scripts/validate_public_dataset.py` |
| Manual public analysis | `scripts/run_public_analysis.py` |
| pytest suite | `tests/test_ingestion.py`, `tests/test_schema_catalog.py` |
| Dependency manifest | `requirements.txt` |
| Research workflow documentation | `docs/research_ingestion.md` |
| GitHub workflows | Five workflow YAML files |

### Code executed

- Current-environment pytest:
  12 passed and 3 skipped.
- Added XLS test was not executable in the ambient environment because
  `xlrd`/openpyxl were missing.
- Clean `requirements.txt` environment:
  14 passed and 1 skipped.
- In the clean environment, successful CSV, XLSX, approval, hash,
  public-input, duplicate-version, CLI and aggregate tests passed.
- Manual XLS verification used an existing non-clinical Statsmodels macrodata
  XLS fixture. With no sheet specified, the multi-sheet XLS was correctly
  rejected for requiring sheet selection. With `Monthly` selected, it parsed
  911 rows and 5 columns.
- `triora --help`, public CLI `--help`, Python compilation and workflow YAML
  parsing were checked.

## 2. Test execution results and coverage

### Existing and added tests

The suite contains schema-role tests plus:

- Four-category schema coverage.
- Missingness, identifier, target and leakage reporting.
- Explicit approval gate enforcement.
- Source immutability and source hash change rejection.
- Rejection reason logs without synthetic row values.
- Public identifier-column rejection.
- Duplicate dataset/version rejection.
- XLSX multi-sheet selection and registered sheet reuse.
- Manual public aggregate analysis.
- Non-clinical aggregate/statistical determinism.
- XLS format test.

The XLS test was skipped in the clean package environment because that
Statsmodels 0.14.4 package did not ship the fixture path it was seeking.
The actual XLS parser was independently exercised successfully with a separate
existing non-clinical Statsmodels XLS file and explicit sheet selection.

### Missing test coverage

- No test for a missing source file.
- No test for invalid permission/acquired-date/access-scope values.
- No test for duplicate CSV header names.
- No test for Excel duplicate column headers.
- No test for a direct call bypassing `run_approved_analysis`.
- No test for registry database tampering or approver identity.
- No test for `source_path` being overwritten or rewritten by ingestion.
- No test for 51-to-30 adenomyosis row classification.
- No test for thyroid age-range validation.
- No test for PCOS AMH/ratio/HCG derived calculations.
- No test for endometriosis rank-biserial/bootstrap/FDR methods.

## 3. Original-versus-new research analysis comparison

| Original script / analysis | New engine implementation | Calculation match | Independently verified | Aggregate safe | Incomplete action |
|---|---|---|---:|---|---|
| `prepare_triora_final_validation.py`: dataset-level descriptive continuous summaries | Schema role: mean, SD, median, IQR, min, max | Partial: same basic formulas, not mean 95% CI | Formula not independently recomputed across all datasets | Yes, with privacy limits | Preserve CI and sample count behavior |
| PCOS AMH column comparison | Both AMH columns summarized separately | No comparison | No | Yes if only aggregates | Add AMH paired completeness/difference summary |
| PCOS FSH/LH ratio validation | FSH, LH and reported ratio summarized separately | No derived-ratio comparison | Reported source ratio median difference was 2.46e-10 median, 0.025 maximum from read-only audit | Yes | Implement ratio provenance/consistency checks |
| PCOS pulse/BP/cycle/extreme value screening | Numeric statistics/min/max, missingness, invalid numeric check | No IQR or explicit extreme screening | No | Yes | Add IQR-only exploratory flagging, not deletion |
| PCOS beta-HCG/progesterone/vitamin D/TSH/prolactin | Continuous summaries | Missing no tail adjudication | Source min/median/max observed separately; HCG I 1.3/20/32460.97 and II 0.110416667/1.99/25000 | Yes | Add source-specific limits/units/adjudication |
| PCOS numeric-coded categorical variables | Schema categorical frequencies; target excluded | Yes for role typing, subject to correct schema | Schema roles inspected and test | Yes | Extend allowed category coverage |
| `pcos_validation.py` IQR and ratio inspection | No IQR or ratio validation | No | No | Yes | Implement optional diagnostic report only |
| `pcos_group_comparison.py` group descriptive comparisons | No group comparison | No | No | Only with group-safe counts | Implement Mann-Whitney or approved method |
| `pcos_statistical_tests.py` Mann-Whitney, rank-biserial, FDR-BH | No test results | No | No | Potentially safe | Independently implement and test |
| Thyroid 04-fix strict parsing | Generic CSV column validation and diagnosis pattern | No strict record-ID/field-count parser | 9172 corrected rows observed, but parser not integrated | Yes only after source verification | Route parser or create equivalent reviewed adapter |
| Thyroid diagnosis/Comment_Status | Both excluded as unvalidated targets | Yes | Schema inspected | Yes | Preserve original codes; no clinical target |
| Thyroid age maximum anomaly | Numeric min/max only | No range rule | Age maximum 65526 and 455/65511/65512/65526 anomalies observed | Yes, but unresolved | Implement explicit range warning, not correction |
| Endometriosis descriptive/group analysis | Descriptive only, plus excluded leakage fields | No Mann-Whitney | No | Yes as aggregates | Implement group-safe group comparisons |
| Endometriosis median bootstrap interval | No implementation | No | No | N/A | Implement `stage 1 - stage 0` direction explicitly |
| Endometriosis rank-biserial effect/FDR-BH | No implementation | No | No | N/A | Implement and independently verify |
| Endometriosis categorical chi-square | No implementation | No | No | Potentially safe | Decide whether table is scientifically interpretable |
| Adenomyosis cleaning: serial-number retention, 30 patients | No patient-row classification | No | Source 51; 30 serial-bearing rows; 21 serial-missing; 2 exact duplicates; 3 fully blank | Not safe for 51-row descriptive reporting | Implement 30/21 classification, preserve missingness |
| Adenomyosis identifier removal and descriptive frequencies | Excludes identifiers only after ingestion | It would not row-filter 51 | Source/processed counts inspected | Partial | Integrate reviewed cleaned 30-row data only in an explicitly separate run |
| Adenomyosis no diagnostic model | No model; aggregate-only | Yes | Test/code inspected | Yes | Retain safeguard |

## 4. Dataset-specific scientific audit

### PCOS

Verified:

- Source is 541 rows and 45 columns.
- No exact duplicate source rows were found.
- 540 of 541 values are present in each AMH column.
- Source contains zero cycle length once.
- Numeric categorical variables are represented as numeric categories in the
  catalog and are excluded from continuous summaries where marked.
- `PCOS (Y/N)` is target-unvalidated and excluded from aggregate features.
- Patient identifiers are declared and aggregate code excludes them.
- The I beta-HCG field is present as `I   beta-HCG(mIU/mL)` and is declared
  continuous; II beta-HCG is also present.

Limitations:

- AMH provenance/relationship is unresolved.
- FSH/LH and extreme values require source adjudication, not deletion.
- The engine does not implement ratio consistency or IQR-only screening.
- The original software output containing `patient_id` must remain outside
  public release. The previous final publication audit also identified this.

### Thyroid

Verified:

- The existing corrected file has 9172 rows and 31 columns.
- Diagnosis and Comment_Status are declared unvalidated and excluded.
- Diagnosis patterns in the catalog pass an all-codes regex for observed
  data, but this does not validate clinical diagnosis.
- The age maximum is 65526. The data contain age anomalies including
  455, 65511, 65512 and 65526.

Limitations:

- The strict parser in `04_fix_thyroid.py` was not routed into the shared
  ingestion engine.
- Generic ingestion would accept a 65526 age unless a range policy is added.
- No unvalidated diagnostic/non-diagnostic grouping is permitted to become a
  confirmed disease label.

### Endometriosis

Verified:

- Source shape is 5000 rows and 15 columns.
- There are no exact duplicate rows.
- Stage is `0` for 2750 and `1` for 2250.
- `Endometriosis_Stage` is target-unvalidated and excluded.
- CA-125, CRP and symptom/family/infertility variables are leakage-screened.

Limitations:

- Stage generation and clinical validation remain unresolved.
- No bootstrap, effect size or FDR-BH comparison exists in the shared engine.
- The original median-difference variable must be computed as
  stage-1 median minus stage-0 median; no result may be described as clinical
  prognosis or diagnosis.

### Adenomyosis

Verified:

- Source is 51 rows and 27 columns.
- It has 30 serial-bearing patient rows and 21 serial-missing rows.
- It has 3 fully blank rows and 2 exact duplicate records.
- The processed cleaned file contains 30 rows and 25 columns.
- `serial no.` and `cr no.` are identifier columns.

Critical limitation:

- The ingestion engine does not filter rows or classify 21 metadata/glossary/
  blank-style rows. It would report against all 51 source rows if asked to
  analyze the source. This is scientifically unacceptable and must be fixed
  before route readiness.

## 5. Ingestion and governance security findings

### High: shared analyzer does not integrate existing scientific logic

The shared engine is a schema-driven descriptive router. It does not call any
original script and does not implement the original statistical comparisons.
Read-only coexistence is safe, but calling this engine a complete pipeline
integration is not supported.

### High: approval status is enforced in `run_approved_analysis`

The execution path checks permission, approval, validation status, access scope,
source hash and revalidation before generating outputs. This is a verified
governance property.

### Medium: registry duplicate versions are immutable, not version-updating

The register operation rejects an existing `(dataset_id, version)` pair.
This avoids accidental overwrite and is fail-safe. It does not support a
replacement in place; the new file must use a new version.

### Medium: source hash and source path are enforced separately

Hash mismatch prevents analysis after re-ingestion. The run also rechecks
the source hash before and after output generation. Source bytes are not written.

### Medium: public-path metadata identity is partially enforced

Public metadata validates permission reference, source path, hash and identifier
status. It is possible to use a manually constructed SQLite registry to alter
approval metadata locally; this is not an adversarial threat model, but approvals
should be logged and protected outside the local machine.

### Medium: registry stores absolute source paths

This is useful locally but must remain private and excluded from public output.
The local `.triora/` directory is ignored by Git. Registry export must not occur.

### Medium: rejection logs do not store raw rows

Attempts store dataset metadata, source hash and reason codes. No raw row values
were observed in successful synthetic tests.

### Low: `.gitignore` exception is broad

It ignores `datasets/*` and explicitly unignores `datasets/public-permitted/**`.
A public-input review process remains the approval authority; `.gitignore` cannot
establish redistribution permission.

## 6. GitHub workflow security findings

### Critical: third-party Actions are not pinned to immutable SHAs

All five workflows use:

- `actions/checkout@v4`
- `actions/setup-python@v5`
- `actions/upload-artifact@v4`

Tags are mutable and do not meet immutable supply-chain pinning. Replace with
verified commit SHAs before publication readiness.

### High: manual workflow approval is externally configurable

The manual workflow uses `environment: research-analysis`, but the environment
must have required reviewers configured. Without that configuration, the
workflow may run with only normal repository access. The workflow also approves
the dataset within the runner after ingestion. Environment approval plus the
code gate is not alone a substitute for preserving an external approver identity.

### Medium: pull request workflows execute untrusted code

PCOS, thyroid, endometriosis and adenomyosis workflows run pytest and public
input validation on `pull_request`. Permissions are contents-read and no restricted
credentials are declared. This is acceptable only if no restricted datasets or
secrets become available to these jobs. The untrusted code also has no
`persist-credentials: false` in checkout.

### Medium: no artifact upload in validation workflows

The four category workflows do not use `upload-artifact`. The manual workflow
is the only artifact-producing workflow and has 14-day retention.

### Verified: manual artifact scope

The manual workflow uploads the generated run directory:

- `statistical_results.csv`
- `data_quality_report.json`
- `reproducibility.json`
- `research_report.md`

It does not upload the source file or SQLite registry. The output path is the
only artifact path from the script. Small category counts may still require
threshold policy for public disclosure.

### Verified: restricted-data isolation

No workflow declares restricted-data mount, secret access or credentials.
The category workflows checkout only repository content and public-permitted
inputs. A pull request cannot access local protected datasets unless a runner
or repository configuration explicitly provides them.

### Low: Python package install supply chain

Direct pinned package versions are used, but pip transitive versions and wheels
are not fully locked with hashes. This is a medium-to-low reproducibility issue,
but not a patient-data breach.

## 7. Critical unresolved defects

### Critical

- **Adenomyosis row selection:** the shared engine does not classify the 51
  source rows and 21 non-patient/metadata rows.
- **Scientific integration:** the shared engine does not reproduce the
  original statistically appropriate endometriosis, PCOS or thyroid analyses.
- **Action pinning:** third-party action tags are not immutable SHAs.

### High

- **Thyroid range validation:** 65526 is accepted as finite continuous data.
- **Endometriosis comparison methods:** no Mann-Whitney, bootstrap CI,
  rank-biserial or FDR-BH implementation.
- **Environment approval:** required reviewers must be configured separately
  and are not verifiable from repository content.

### Medium

- **XLS test portability:** the portable test fixture is missing in clean
  Statsmodels 0.14.4 and is skipped; a manual non-clinical XLS test passed.
- **No direct minimum aggregate cell threshold:** category frequencies can
  expose small public subgroups.
- **No mean-CI/FDR/derived-PCOS implementation verification.**
- **No audit of Action SHA provenance from GitHub.**

### Low

- **Requirements transitive dependencies:** no hashes or lockfile.
- **Registry approver model:** approver/reason are text fields and no external
  identity signing is implemented.

## 8. Recommended implementation sequence

1. Implement an explicit Adenomyosis dataset adapter that distinguishes
   serial-bearing patient records, duplicate records, fully blank rows and
   metadata/glossary rows. Default to no analysis until row classification is
   approved.
2. Add PCOS derived checks only as exploratory fields: AMH consistency,
   FSH/LH consistency, IQR flags and numeric-coded category frequencies.
3. Add thyroid strict source parsing: exact field counts, record-ID handling,
   diagnosis regex, comment status and explicit age-range anomaly reporting.
4. Implement endometriosis stage comparison behind a separate reviewed adapter:
   Mann-Whitney U, rank-biserial effect, stage-1 minus stage-0 bootstrap
   median-difference interval, FDR-BH and categorical reporting only when
   scientifically justified.
5. Add an analyzer contract test comparing every new calculation to a known
   independent reference implementation.
6. Pin all third-party Actions to immutable commit SHAs and verify each action
   identity.
7. Configure the `research-analysis` environment with required reviewers and
   an approver policy; reject a workflow dispatch until environment protection
   is confirmed.
8. Add CSV header, Excel header, invalid permission, missing source, age-range,
   Adenomyosis row-classification and one-row threshold tests.
9. Add a hash lock or constraints lock for transitive Python dependencies.
10. Only after these changes, route original pipeline analyses one at a time
    through independently verified adapters that preserve privacy safeguards.

## 9. Final readiness assessment

**Not publication-ready and not pipeline-integrated.**

Confirmed:

- Ingestion code exists and is executable.
- Source datasets were not modified.
- Existing tests largely pass.
- Approval status is enforced in the analysis execution path.
- Public artifacts are aggregate-only by code structure.
- Category workflows do not upload restricted or restricted-patient data.

Not confirmed:

- That the shared engine reproduces scientifically appropriate original
  analyses.
- That Adenomyosis 30-patient analysis is selected.
- That thyroid age anomalies are governed.
- That endometriosis effect sizes and intervals are implemented correctly.
- That GitHub Actions are immutable against supply-chain tag movement.
- That the manual environment has required reviewers configured.

No clinical validation, model performance or diagnostic accuracy is claimed in
this audit.
