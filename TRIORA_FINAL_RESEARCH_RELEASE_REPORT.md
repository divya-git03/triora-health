# TRIORA Final Research Release Report

**Report date:** 2026-12-14  
**Package version:** `0.1.0`  
**Final evidence-based decision:** **NOT PUBLICATION-READY — scientific
independent validation and publication authorization remain unresolved**

## 1. Actual changes made

Verified code remediation:

- Added `_categorical_frequency_rows` to emit categorical frequencies,
  `MISSING`, all-row denominators, and missing percentages.
- Applied the frequency helper to PCOS categorical fields.
- Routed adenomyosis schema-categorical fields through frequencies instead of
  `_numeric_stats`.
- Preserved adenomyosis continuous fields as schema-declared continuous fields.
- Added focused regression tests for PCOS missing categories and adenomyosis
  categorical output.
- Updated statistical and remediation documentation.

No scientific method was replaced with a predictive model or diagnostic
classifier. No source dataset or historical output was modified.

## 2. Test results

Clean Python 3.12.16 audit rerun:

- Full suite: **70 passed, 1 skipped**
- Public-CI selection: **67 passed, 1 skipped, 3 deselected**
- One skip: unavailable XLS macrodata fixture.
- Four-area synthetic demo: success; repeated source/result matches.
- Independent arithmetic: Mann-Whitney p=0.1, rank-biserial=1.0,
  FDR-BH=0.1, median difference=10.0 for a synthetic example.
- No test result is clinical-performance evidence.

## 3. Scientific findings

Key CRITICAL/HIGH findings:

- No independent external clinical cohort or diagnostic-performance validation.
- PCOS `PCOS (Y/N)` semantics and classification criteria remain unverified.
- Thyroid diagnosis/comment labels remain unverified.
- Endometriosis stage validity and source conversion remain unverified.
- Adenomyosis patient-like classification is structural and cannot establish
  diagnosis or patient identity.
- Categorical output defects were found and corrected.
- Mann-Whitney, FDR-BH, and bootstrap methods are implemented but exploratory.

## 4. Unresolved limitations

- External independent dataset validation.
- Clinical adjudication and label provenance.
- Missingness mechanism and representativeness.
- Calibration and diagnostic performance.
- Prospective or held-out evaluation.
- Copyright-holder and 44-file approvals.
- Active license/NOTICE decision.
- GitHub account/repository/settings verification.

## 5. Approved for publication

No file is legally approved by this audit. Four low-risk files were previously
listed for content review, but their publication does not grant project
licensing or clear 44 source/test/documentation files:

- `.gitignore`
- `pytest.ini`
- `requirements.txt`
- `requirements-py312.lock`

The exact final public list requires maintainer rights-holder decisions.

## 6. Excluded

- All datasets and derived outputs.
- All notebooks.
- Local registry/databases.
- Local environment and cache directories.
- Git metadata.
- Credentials and private keys.
- Internal audit reports and superseded publication drafts.
- Legacy restricted cleaning and data-inspection scripts.

## 7. GitHub publication

- Repository URL: not available.
- Commit hash: none.
- Remote: none.
- Authentication: not established.
- Publication: not performed.

## 8. Exact authorization requirements

1. Authorized copyright-holder identity and Apache-2.0 grant.
2. Completion of all 44 file-level approvals.
3. Verified third-party/copy provenance and NOTICE decision.
4. Dataset/publication decisions for any data-derived documentation.
5. GitHub account owner authentication and repository target.
6. Repository branch, Actions, environment, secret, and access settings.
7. Explicit commit/push authorization after staged-diff review.

## 9. Software/scientific status

| Status | Decision |
|---|---|
| Software verification | Verified for Python 3.12.16 |
| Scientific evidence verification | Not complete |
| Statistical verification | Implemented methods verified computationally; clinical validation absent |
| Independent dataset validation | Not established |
| Reproducibility | Verified for synthetic/software scope |
| Security/privacy | Local controls strong; external GitHub settings unverified |
| Copyright/licensing | Blocked |
| GitHub publication | Not performed |

The result is suitable for further independent scientific and technical review,
not for public clinical claims or public release until the listed gates are
closed.
