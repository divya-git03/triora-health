"""Create a non-patient-level original-versus-new analysis matrix."""

from __future__ import annotations

import json
from pathlib import Path

import pandas as pd


ROWS = [
    {
        "disease": "PCOS",
        "original_script": "notebooks/analysis/analysis/pcos_validation.py",
        "analysis_purpose": "AMH, FSH/LH, extreme-value and continuous summaries",
        "new_component": "triora/research_analysis.py",
        "classification": "C",
        "numerically_equivalent": "not_verified",
        "aggregate_safe": "yes",
        "limitation": "AMH provenance and ratio units require source review",
    },
    {
        "disease": "PCOS",
        "original_script": "notebooks/analysis/analysis/notebooks/analysis/notebooks/analysis/analysis/pcos_statistical_tests.py",
        "analysis_purpose": "Mann-Whitney, rank-biserial and FDR-BH",
        "new_component": "triora/research_analysis.py",
        "classification": "C",
        "numerically_equivalent": "not_verified",
        "aggregate_safe": "yes",
        "limitation": "Legacy output not independently diffed",
    },
    {
        "disease": "Thyroid",
        "original_script": "04_fix_thyroid.py",
        "analysis_purpose": "Strict source parsing and corrected-file generation",
        "new_component": "triora/thyroid.py",
        "classification": "C",
        "numerically_equivalent": "not_verified",
        "aggregate_safe": "yes",
        "limitation": "Anomaly 65526 preserved and requires adjudication",
    },
    {
        "disease": "Endometriosis",
        "original_script": "notebooks/analysis/endometriosis_analysis.py",
        "analysis_purpose": "Exploratory stage comparisons",
        "new_component": "triora/research_analysis.py",
        "classification": "C",
        "numerically_equivalent": "not_verified",
        "aggregate_safe": "yes",
        "limitation": "Stage validity and leakage remain unresolved",
    },
    {
        "disease": "Adenomyosis",
        "original_script": "notebooks/analysis/adenomyosis_cleaning.py",
        "analysis_purpose": "30-patient row selection and descriptive analysis",
        "new_component": "triora/row_classification.py",
        "classification": "C",
        "numerically_equivalent": "not_verified",
        "aggregate_safe": "yes",
        "limitation": "Patient-like does not establish authenticated patient status",
    },
]


def main() -> int:
    output_dir = Path("research_results")
    output_dir.mkdir(parents=True, exist_ok=True)
    csv_path = output_dir / "TRIORA_pipeline_comparison.csv"
    json_path = output_dir / "TRIORA_pipeline_comparison.json"
    if csv_path.exists() or json_path.exists():
        raise FileExistsError(
            "comparison_output_exists_use_a_new_versioned_output_directory"
        )
    frame = pd.DataFrame(ROWS)
    frame.to_csv(csv_path, index=False)
    json_path.write_text(
        json.dumps({"comparison_version": "1", "comparisons": ROWS}, indent=2),
        encoding="utf-8",
    )
    print(json.dumps({"csv": str(csv_path), "json": str(json_path)}, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
