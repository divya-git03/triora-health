# TRIORA Final Readiness Assessment

This is an evidence-based status, not a clinical validation score.

| Dimension | Evidence | Defects and risks | Status |
|---|---|---|---|
| Scientific correctness | Disease-specific adapters and exclusions exist | AMH provenance, stage validity and exact legacy numerical equivalence remain unresolved | Limited |
| Statistical validity | Independent libraries implement Mann-Whitney and FDR-BH; bootstrap direction is explicit | Independent external cross-check remains incomplete | Limited |
| Governance | Source hash, approval and row classification gates exist | Local approver identity and external permissions require review | Controlled locally |
| Reproducibility | Pinned dependencies and deterministic calculations | Historical exact equivalence not yet documented | Partial |
| Software reliability | Registry, CLI and tests exist | Excel package fixtures, edge cases and output version enforcement need expansion | Improving |
| Security/privacy | Public artifacts, identifier screening and immutable action SHAs exist | GitHub environment reviewers must be configured externally | Partial |
| Research usefulness | Exploratory aggregate analyses and version-comparison support exist | No clinical interpretation or diagnostic claim | Research-only |

## Evidence-based scorecard

| Dimension | Score / 10 | Basis |
|---|---:|---|
| Scientific correctness | 6 | Disease adapters exist, but AMH provenance, stage validity and exact legacy equivalence are unresolved |
| Statistical validity | 7 | Independent SciPy verification performed; external reference cross-check and clinical method review remain incomplete |
| Data quality and governance | 7 | Hashes, approvals and Adenomyosis classification exist; source permissions remain owner-controlled |
| Reproducibility | 7 | Clean environment and deterministic calculations are tested; exact legacy comparison is incomplete |
| Software reliability | 8 | 28 clean-environment tests pass; one XLS fixture is package-dependent |
| Security and privacy | 8 | Least privilege, immutable action SHAs and artifact allowlists are implemented; environment protections require GitHub settings review |
| Research usefulness | 7 | Useful for controlled exploratory aggregate research, not clinical use |

The platform is not ready to support diagnostic or clinical claims. It is ready
for approved, aggregate exploratory work only after the unresolved source and
environment controls are addressed by authorized reviewers.
