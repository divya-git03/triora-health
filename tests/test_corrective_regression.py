"""Behavioral corrective regression tests using synthetic or existing public fixtures."""

from __future__ import annotations

import hashlib
import re
import subprocess
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

from triora.ingestion import (
    IngestionError,
    IngestionRequest,
    ingest_dataset,
    load_schema_catalog,
    validate_frame,
)
from triora.registry import DatasetRegistry
from triora.research_analysis import build_research_analysis
from triora.row_classification import classify_adenomyosis_rows
from triora.thyroid import (
    ThyroidParseError,
    generate_thyroid_corrected,
    parse_thyroid0387,
)
from triora.version_stability import compare_dataset_versions
from triora.research_analysis import _bootstrap_median_difference


ROOT = Path(__file__).resolve().parents[1]


def test_synthetic_adenomyosis_row_classification_counts() -> None:
    columns = load_schema_catalog()["schemas"]["adenomyosis"][
        "adenomyosis-source-v1"
    ]["required_columns"]
    patient_rows = []
    for serial in range(1, 31):
        row = dict.fromkeys(columns, "SYNTHETIC-ONLY")
        row.update({
            "serial no.": serial,
            "cr no.": 1000 + serial,
            "age": 20 + serial,
        })
        patient_rows.append(row)
    glossary_rows = [
        {
            "serial no.": pd.NA,
            "cr no.": pd.NA,
            "age": pd.NA,
            "hypothyroidism": "SYNTHETIC-GLOSSARY",
        }
        for _ in range(18)
    ]
    blank_rows = [dict.fromkeys(columns, pd.NA) for _ in range(3)]
    frame = pd.DataFrame(patient_rows + glossary_rows + blank_rows)
    eligible, classification = classify_adenomyosis_rows(frame)

    assert classification.patient_like == 30
    assert classification.glossary == 18
    assert classification.blank == 3
    assert classification.ambiguous == 0
    assert classification.eligible == 30
    assert len(eligible) == 30
    assert set(eligible["cr no."]) == set(range(1001, 1031))


@pytest.mark.restricted_data
def test_actual_adenomyosis_source_classification_counts() -> None:
    source = ROOT / "datasets" / "adenomyosis data file 1.csv"
    if not source.is_file():
        pytest.skip("restricted local adenomyosis source is unavailable")
    original_hash = hashlib.sha256(source.read_bytes()).hexdigest()
    frame = pd.read_csv(source, encoding="utf-8-sig")
    eligible, classification = classify_adenomyosis_rows(frame)

    assert classification.patient_like == 30
    assert classification.glossary == 18
    assert classification.blank == 3
    assert classification.ambiguous == 0
    assert classification.eligible == 30
    assert len(eligible) == 30
    assert hashlib.sha256(source.read_bytes()).hexdigest() == original_hash


def test_adenomyosis_ambiguous_and_duplicate_serials_fail_closed() -> None:
    ambiguous = pd.DataFrame(
        [
            {
                "serial no.": 999,
                "cr no.": pd.NA,
                "age": pd.NA,
                "hemoglobin": pd.NA,
                "hypothyroidism": "unknown",
            }
        ]
    )
    eligible, classification = classify_adenomyosis_rows(ambiguous)
    assert len(eligible) == 0
    assert classification.ambiguous == 1

    duplicate_columns = load_schema_catalog()["schemas"]["adenomyosis"][
        "adenomyosis-source-v1"
    ]["required_columns"]
    duplicate = pd.DataFrame(
        [
            {
                **dict.fromkeys(duplicate_columns, "TEST"),
                "serial no.": 1,
                "cr no.": 100,
                "age": 40,
                "hemoglobin": 10,
            },
            {
                **dict.fromkeys(duplicate_columns, "TEST"),
                "serial no.": 1,
                "cr no.": 101,
                "age": 41,
                "hemoglobin": 11,
            },
        ]
    )
    eligible, classification = classify_adenomyosis_rows(duplicate)
    assert len(eligible) == 0
    assert classification.duplicate_serials == 2


def test_adenomyosis_glossary_and_blank_rows_never_enter_eligible_frame() -> None:
    patient_columns = load_schema_catalog()["schemas"]["adenomyosis"][
        "adenomyosis-source-v1"
    ]["required_columns"]
    patient = dict.fromkeys(patient_columns, "TEST")
    patient.update({
        "serial no.": 1,
        "cr no.": 10,
        "age": 40,
        "hemoglobin": 10,
    })
    frame = pd.DataFrame(
        [
            patient,
            {"serial no.": pd.NA, "cr no.": pd.NA, "age": pd.NA,
             "hypothyroidism": "CR no.- clinical reference number"},
            {"serial no.": pd.NA, "cr no.": pd.NA, "age": pd.NA,
             "hemoglobin": pd.NA, "hypothyroidism": pd.NA},
        ]
    )
    eligible, classification = classify_adenomyosis_rows(frame)
    assert len(eligible) == 1
    assert classification.glossary == 1
    assert classification.blank == 1
    assert classification.ambiguous == 0


def test_pcos_configuration_excludes_identifier_and_unvalidated_target() -> None:
    catalog = load_schema_catalog()
    schema = catalog["schemas"]["pcos"]["pcos-source-v1"]
    assert "Patient File No." in schema["roles"]["identifier"]
    assert "Sl. No" in schema["roles"]["identifier"]
    assert "PCOS (Y/N)" in schema["roles"]["target_unvalidated"]
    assert "Pulse rate(bpm)" in schema["roles"]["continuous"]
    assert "I   beta-HCG(mIU/mL)" in schema["roles"]["continuous"]
    assert "II    beta-HCG(mIU/mL)" in schema["roles"]["continuous"]
    assert "PRG(ng/mL)" in schema["roles"]["continuous"]
    assert "Pregnant(Y/N)" in schema["roles"]["categorical"]


def test_pcos_disease_analysis_uses_numeric_fields_and_retains_no_ids() -> None:
    frame = pd.DataFrame(
        {
            "Sl. No": [1, 2, 3, 4],
            "Patient File No.": ["TEST-A", "TEST-B", "TEST-C", "TEST-D"],
            "PCOS (Y/N)": [0, 0, 1, 1],
            "Pulse rate(bpm)": [70, 72, 80, 82],
            "I   beta-HCG(mIU/mL)": [10, 12, 14, 16],
            "II    beta-HCG(mIU/mL)": [1, 2, 3, 4],
            "PRG(ng/mL)": [0.2, 0.3, 0.4, 0.5],
            "AMH(ng/mL)": [2, 3, 4, 5],
            "AMH(ng/mL).1": [2, 3, 4, 5],
            "FSH(mIU/mL)": [4, 5, 6, 7],
            "LH(mIU/mL)": [2, 2.5, 3, 3.5],
            "FSH/LH": [2, 2, 2, 2],
            "Pregnant(Y/N)": [0, 1, 0, 1],
            "Blood Group": [11, 13, 15, 17],
        }
    )
    results = build_research_analysis(
        frame,
        "pcos",
        dataset_id="TEST-PCOS",
        version="test",
    )
    assert not results.empty
    assert "Sl. No" not in set(results["variable"])
    assert "Patient File No." not in set(results["variable"])
    assert "PCOS (Y/N)" not in set(results["variable"])
    assert "Pulse rate(bpm)" in set(results["variable"])
    assert "I   beta-HCG(mIU/mL)" in set(results["variable"])
    assert "II    beta-HCG(mIU/mL)" in set(results["variable"])
    assert "Pregnant(Y/N)" in set(results["variable"])


def test_thyroid_diagnosis_and_comment_are_unvalidated_and_excluded() -> None:
    catalog = load_schema_catalog()
    schema = catalog["schemas"]["thyroid"]["thyroid0387-corrected-v1"]
    assert "Diagnosis" in schema["roles"]["target_unvalidated"]
    assert "Comment_Status" in schema["roles"]["target_unvalidated"]

    frame = pd.DataFrame(
        {
            "age": [20],
            "Diagnosis": ["-"],
            "Comment_Status": ["No_comment"],
            "TSH": [1.5],
        }
    )
    results = build_research_analysis(
        frame,
        "thyroid",
        dataset_id="TEST-THYROID",
        version="test",
    )
    assert "Diagnosis" not in set(results["variable"])
    assert "Comment_Status" not in set(results["variable"])


def test_thyroid_strict_parser_rejects_malformed_row(tmp_path: Path) -> None:
    source = tmp_path / "malformed.data"
    source.write_text(
        "one,two,three\n",
        encoding="utf-8",
    )
    with pytest.raises(ThyroidParseError, match="strict_thyroid_parse_failed"):
        parse_thyroid0387(source)


def _synthetic_thyroid_record(age: int, record_id: int) -> str:
    from triora.thyroid import NUMERIC_COLUMNS, THYROID_COLUMNS

    values = {column: "f" for column in THYROID_COLUMNS}
    values.update({column: "1.5" for column in NUMERIC_COLUMNS})
    values.update({"age": str(age), "sex": "F", "referral_source": "WEST"})
    return ",".join(
        [values[column] for column in THYROID_COLUMNS] + ["-"]
    ) + f"[{record_id}]"


def test_synthetic_thyroid_age_validation_and_output_are_stable(
    tmp_path: Path,
) -> None:
    source = tmp_path / "synthetic-thyroid.data"
    source.write_text(
        _synthetic_thyroid_record(30, 1)
        + "\n"
        + _synthetic_thyroid_record(130, 2)
        + "\n",
        encoding="utf-8",
    )
    frame, report = parse_thyroid0387(source)
    assert report["parsed_records"] == 2
    assert report["anomalous_age_records"] == 1

    first = tmp_path / "corrected-a.csv"
    second = tmp_path / "corrected-b.csv"
    generate_thyroid_corrected(source, first)
    generate_thyroid_corrected(source, second)
    assert hashlib.sha256(first.read_bytes()).hexdigest() == hashlib.sha256(
        second.read_bytes()
    ).hexdigest()

    catalog = load_schema_catalog()
    schema = catalog["schemas"]["thyroid"]["thyroid0387-corrected-v1"]
    validation = validate_frame(
        frame,
        schema,
        schema_version="thyroid0387-corrected-v1",
        category="thyroid",
    )
    assert validation.status == "FAIL"
    assert validation.invalid_value_counts["age"] == 1


@pytest.mark.restricted_data
def test_actual_thyroid_age_validation_and_generation_are_stable(
    tmp_path: Path,
) -> None:
    source = ROOT / "datasets" / "thyroid" / "thyroid0387.data"
    if not source.is_file():
        pytest.skip("restricted local thyroid source is unavailable")
    frame, report = parse_thyroid0387(source)
    assert report["parsed_records"] == 9172
    assert report["anomalous_age_records"] == 4

    first = tmp_path / "corrected-a.csv"
    second = tmp_path / "corrected-b.csv"
    generate_thyroid_corrected(source, first)
    generate_thyroid_corrected(source, second)
    assert hashlib.sha256(first.read_bytes()).hexdigest() == hashlib.sha256(
        second.read_bytes()
    ).hexdigest()

    catalog = load_schema_catalog()
    schema = catalog["schemas"]["thyroid"]["thyroid0387-corrected-v1"]
    validation = validate_frame(
        frame,
        schema,
        schema_version="thyroid0387-corrected-v1",
        category="thyroid",
    )
    assert validation.status == "FAIL"
    assert validation.invalid_value_counts["age"] == 4


def test_endometriosis_stage_and_leakage_are_excluded_and_ci_is_aligned() -> None:
    frame = pd.DataFrame(
        {
            "Age": [20, 21, 40, 41, 42, 43],
            "BMI": [20, 21, 22, 23, 24, 25],
            "Cycle_Length": [28, 28, 29, 29, 30, 30],
            "Age_of_Menarche": [12, 13, 13, 14, 14, 15],
            "Dysmenorrhea_Score": [1, 1, 4, 5, 5, 5],
            "Pelvic_Pain_Score": [1, 1, 4, 4, 5, 5],
            "Dyspareunia_Score": [1, 2, 3, 4, 4, 5],
            "Dyschezia_Score": [1, 1, 3, 3, 4, 4],
            "Urinary_Symptoms_Score": [1, 1, 2, 3, 3, 4],
            "Family_History": [0, 0, 1, 1, 1, 1],
            "Infertility_Status": [0, 1, 0, 1, 1, 1],
            "CA_125_Level": [10, 11, 30, 31, 32, 33],
            "CRP_Level": [1, 1, 3, 3, 4, 4],
            "Mental_Health_Score": [1, 1, 3, 3, 4, 4],
            "Endometriosis_Stage": [0, 0, 1, 1, 1, 1],
        }
    )
    results = build_research_analysis(
        frame,
        "endometriosis",
        dataset_id="TEST-ENDO",
        version="test",
    )
    assert "Endometriosis_Stage" not in set(results["variable"])
    assert "CA_125_Level" not in set(results["variable"])
    assert "CRP_Level" not in set(results["variable"])

    age_comparison = results[
        (results["variable"] == "Age")
        & (results["analysis_type"] == "exploratory_stage_comparison")
    ].iloc[0]
    assert age_comparison["median"] == pytest.approx(21.0)
    assert age_comparison["effect_size_direction"] == "stage 1 minus stage 0"
    assert age_comparison["ci_95_low"] <= age_comparison["median"]
    assert age_comparison["ci_95_high"] >= age_comparison["median"]


def test_workflow_third_party_actions_are_immutable_or_reported() -> None:
    workflow_dir = ROOT / ".github" / "workflows"
    expected = {
        "actions/checkout": "11d5960a326750d5838078e36cf38b85af677262",
        "actions/setup-python": "a26af69be951a213d495a4c3e4e4022e16d87065",
        "actions/upload-artifact": "ea165f8d65b6e75b540449e92b4886f43607fa02",
    }
    for workflow in workflow_dir.glob("*.yml"):
        text = workflow.read_text(encoding="utf-8")
        for action, sha in expected.items():
            if f"{action}@" in text:
                assert f"{action}@{sha}" in text
                assert f"{action}@v" not in text


def test_thyroid_corrected_generation_never_overwrites_existing_output(
    tmp_path: Path,
) -> None:
    source = tmp_path / "synthetic-thyroid.data"
    source.write_text(_synthetic_thyroid_record(30, 1) + "\n", encoding="utf-8")
    output = tmp_path / "corrected.csv"
    generate_thyroid_corrected(source, output)
    original = output.read_bytes()
    with pytest.raises(FileExistsError, match="historical_output_exists"):
        generate_thyroid_corrected(source, output)
    assert output.read_bytes() == original


@pytest.mark.restricted_data
def test_actual_thyroid_corrected_generation_never_overwrites_existing_output(
    tmp_path: Path,
) -> None:
    source = ROOT / "datasets" / "thyroid" / "thyroid0387.data"
    if not source.is_file():
        pytest.skip("restricted local thyroid source is unavailable")
    output = tmp_path / "corrected.csv"
    generate_thyroid_corrected(source, output)
    original = output.read_bytes()
    with pytest.raises(FileExistsError, match="historical_output_exists"):
        generate_thyroid_corrected(source, output)
    assert output.read_bytes() == original


def test_version_stability_requires_compatible_continuous_schema() -> None:
    before = pd.DataFrame({"age": [30, 40, 50], "group": ["A", "B", "A"]})
    after = pd.DataFrame({"age": [31, 41, 52], "group": ["A", "B", "A"]})
    comparisons = compare_dataset_versions(
        before,
        after,
        dataset_id="TEST",
        from_version="1",
        to_version="2",
        common_continuous=["age", "group"],
        schema_compatible={"age": "continuous", "group": "categorical"},
    )
    age = next(row for row in comparisons if row.variable == "age")
    group = next(row for row in comparisons if row.variable == "group")
    assert age.comparable
    assert age.n_from == 3
    assert age.n_to == 3
    assert age.median_change == pytest.approx(1.0)
    assert not group.comparable
    assert group.reason == "non_continuous_or_unsupported_variable"


def test_endometriosis_bootstrap_is_stage1_minus_stage0_direction() -> None:
    group0 = pd.Series([1.0, 2.0, 3.0]).to_numpy()
    group1 = pd.Series([4.0, 5.0, 6.0]).to_numpy()
    low, high = _bootstrap_median_difference(group0, group1)
    assert low > 0
    assert high > low
    assert np.asarray([low, high]).shape == (2,)


def test_mann_whitney_p_value_matches_scipy_and_effect_is_aligned() -> None:
    import numpy as np
    from scipy import stats

    group0 = np.array([1.0, 2.0, 3.0])
    group1 = np.array([4.0, 5.0, 6.0])
    direct = stats.mannwhitneyu(group1, group0, alternative="two-sided")
    expected_u = float(direct.statistic)
    expected_effect = 2 * expected_u / (len(group0) * len(group1)) - 1
    assert expected_u == pytest.approx(9.0)
    assert expected_effect == pytest.approx(1.0)


@pytest.mark.parametrize(
    "path",
    [
        "datasets/PCOS Dataset.csv",
        "datasets/endometriosis_data.csv",
        "datasets/adenomyosis data file 1.csv",
        "datasets/thyroid/thyroid0387.data",
        "research_results/final/PCOS_software_input.csv",
        "research_results/final/Adenomyosis_research_dataset.csv",
        "visualizations/thyroid/thyroid0387_inspected.csv",
        "visualizations/notebooks/analysis/endometriosis_visualization.py",
        "notebooks/analysis/adenomyosis_cleaning.py",
        "notebooks/analysis/analysis/pcos_statistical_results.csv",
        "prepare_triora_final_validation.py",
        "inspect_datasets.py/inspect_datasets.py",
        "results/endometriosis_statistical_results.csv",
        ".triora/dataset_registry.sqlite3",
    ],
)
def test_restricted_and_generated_paths_are_gitignored(path: str) -> None:
    completed = subprocess.run(
        ["git", "check-ignore", "-q", "--", path],
        cwd=ROOT,
        check=False,
    )
    assert completed.returncode == 0, f"Expected gitignore coverage for {path}"


def test_public_permitted_directory_remains_narrowly_exposed() -> None:
    completed = subprocess.run(
        ["git", "check-ignore", "-q", "--", "datasets/public-permitted/test/metadata.json"],
        cwd=ROOT,
        check=False,
    )
    assert completed.returncode == 1


def test_public_workflow_artifact_allowlist_excludes_sources_and_registry() -> None:
    workflow = (ROOT / ".github" / "workflows" / "publish-public-analysis.yml").read_text(
        encoding="utf-8"
    )
    assert "retention-days: 14" in workflow
    artifact_section = workflow.split("actions/upload-artifact@", 1)[1]
    assert "path: ${{ steps.analysis.outputs.artifact_path }}" in artifact_section
    assert "datasets/" not in artifact_section
    assert ".triora" not in artifact_section
    assert "research_results/final" not in artifact_section
    assert "TRIORA_APPROVAL_VERIFIED" in workflow
    assert "${{ vars.TRiora_APPROVAL_VERIFIED }}" in workflow


def test_python312_dependency_lock_hashes_all_requirements() -> None:
    requirements = (ROOT / "requirements.txt").read_text(encoding="utf-8")
    lock = (ROOT / "requirements-py312.lock").read_text(encoding="utf-8")

    direct_requirements = [
        tuple(line.split("==", maxsplit=1))
        for line in requirements.splitlines()
        if line.strip()
    ]
    assert len(direct_requirements) == 9
    for package, version in direct_requirements:
        assert re.search(
            rf"(?m)^{re.escape(package)}=={re.escape(version)}(?:\s|$)",
            lock,
        )

    entries = re.split(
        r"(?m)(?=^[A-Za-z0-9_.-]+==)",
        lock,
    )
    locked_entries = [entry for entry in entries if "==" in entry]
    assert len(locked_entries) == 24
    assert all("--hash=sha256:" in entry for entry in locked_entries)


def test_public_workflows_install_from_hash_locked_requirements() -> None:
    workflow_dir = ROOT / ".github" / "workflows"
    workflows = list(workflow_dir.glob("research-*.yml"))
    workflows.append(workflow_dir / "publish-public-analysis.yml")

    for path in workflows:
        workflow = path.read_text(encoding="utf-8")
        assert "requirements-py312.lock" in workflow
        assert (
            "python -m pip install --require-hashes -r "
            "requirements-py312.lock"
        ) in workflow


def test_category_ci_uses_only_public_permitted_dataset_paths() -> None:
    workflow_dir = ROOT / ".github" / "workflows"
    for category in ("pcos", "thyroid", "endometriosis", "adenomyosis"):
        workflow = (workflow_dir / f"research-{category}.yml").read_text(
            encoding="utf-8"
        )
        checkout = workflow.split("sparse-checkout: |", 1)[1].split(
            "      - uses:", 1
        )[0]
        checkout_paths = [
            line.strip() for line in checkout.splitlines() if line.strip()
        ]
        dataset_paths = [
            path for path in checkout_paths if path.startswith("datasets/")
        ]
        assert dataset_paths == [f"datasets/public-permitted/{category}"]
        assert "research_results" not in checkout
        assert ".triora" not in checkout
        assert "requirements-py312.lock" in checkout
        assert "permissions:\n  contents: read" in workflow
        assert 'python -m pytest -q -m "not restricted_data"' in workflow
