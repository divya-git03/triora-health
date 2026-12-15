"""Tests use explicitly synthetic TEST-ONLY values, never clinical observations."""

from __future__ import annotations

import hashlib
import json
import shutil
import statsmodels
from dataclasses import replace
from pathlib import Path

import pandas as pd
import pytest

from triora.analysis import AnalysisGateError, run_approved_analysis
from triora.ingestion import (
    IngestionError,
    IngestionRequest,
    _read_dataset,
    ingest_dataset,
    load_schema_catalog,
    validate_frame,
)
from triora.registry import DatasetRegistry
from scripts.run_public_analysis import run_public_analysis


def _test_catalog() -> dict:
    return {
        "schemas": {
            "pcos": {
                "test-v1": {
                    "required_columns": [
                        "record_id",
                        "measure",
                        "group",
                        "outcome",
                        "risk_label",
                    ],
                    "roles": {
                        "identifier": ["record_id"],
                        "target_unvalidated": ["outcome"],
                        "continuous": ["measure"],
                        "count": [],
                        "categorical": ["group", "risk_label"],
                        "ordinal": [],
                        "potential_leakage": ["risk_label"],
                    },
                    "allowed_values": {"group": ["A", "B"]},
                }
            }
        }
    }


def _write_test_csv(path: Path) -> bytes:
    pd.DataFrame(
        {
            "record_id": ["TEST-ONLY-1", "TEST-ONLY-2", "TEST-ONLY-3"],
            "measure": [1.0, 3.0, 5.0],
            "group": ["A", "B", "A"],
            "outcome": [0, 1, 0],
            "risk_label": ["x", "y", "x"],
        }
    ).to_csv(path, index=False)
    return path.read_bytes()


def _request(path: Path, *, version: str = "v1") -> IngestionRequest:
    return IngestionRequest(
        dataset_id="safe-test",
        category="pcos",
        source_path=path,
        source="TEST-ONLY fixture; no patient observations",
        version=version,
        acquired_date="2026-01-10",
        permission_status="verified",
        access_scope="controlled",
        permission_reference="local-test-approval",
        schema_version="test-v1",
        expected_rows=3,
    )


def test_schema_catalog_covers_four_categories() -> None:
    catalog = load_schema_catalog()
    assert set(catalog["schemas"]) == {
        "pcos",
        "thyroid",
        "endometriosis",
        "adenomyosis",
    }


def test_validate_frame_counts_missingness_and_preserves_categorical_roles() -> None:
    frame = pd.DataFrame(
        {
            "record_id": ["TEST-ONLY-1", "TEST-ONLY-2"],
            "measure": ["1.5", None],
            "group": ["A", "B"],
            "outcome": [0, 1],
            "risk_label": ["x", "y"],
        }
    )
    report = validate_frame(
        frame,
        _test_catalog()["schemas"]["pcos"]["test-v1"],
        schema_version="test-v1",
    )
    assert report.status == "WARNING"
    assert report.missingness["measure"] == {"count": 1, "percentage": 50.0}
    assert report.identifier_columns == ["record_id"]
    assert report.unvalidated_target_columns == ["outcome"]
    assert report.potential_leakage_columns == ["outcome", "risk_label"]


def test_approval_gates_aggregate_outputs_and_source_is_immutable(
    tmp_path: Path,
) -> None:
    source_path = tmp_path / "test-only.csv"
    original_bytes = _write_test_csv(source_path)
    original_hash = hashlib.sha256(original_bytes).hexdigest()
    registry = DatasetRegistry(tmp_path / "registry.sqlite3")
    attempt_id, report = ingest_dataset(
        _request(source_path), registry, catalog=_test_catalog()
    )
    assert attempt_id
    assert report.row_count == 3
    with pytest.raises(AnalysisGateError, match="explicit_approval_required"):
        run_approved_analysis(
            registry,
            dataset_id="safe-test",
            version="v1",
            output_root=tmp_path / "outputs",
            catalog=_test_catalog(),
        )

    registry.approve_dataset(
        dataset_id="safe-test",
        version="v1",
        approver="TEST-ONLY reviewer",
        reason="Test explicit approval gate.",
        acknowledge_warnings=True,
    )
    output = run_approved_analysis(
        registry,
        dataset_id="safe-test",
        version="v1",
        output_root=tmp_path / "outputs",
        catalog=_test_catalog(),
    )
    repeat_output = run_approved_analysis(
        registry,
        dataset_id="safe-test",
        version="v1",
        output_root=tmp_path / "outputs",
        catalog=_test_catalog(),
    )
    result = pd.read_csv(output / "statistical_results.csv")
    assert set(result["variable"]) == {"measure", "group"}
    assert "category_value" in result.columns
    measure = result.loc[result["variable"] == "measure"].iloc[0]
    assert measure["mean"] == pytest.approx(3.0)
    assert measure["standard_deviation"] == pytest.approx(2.0)
    assert not any(
        value in output.joinpath("statistical_results.csv").read_text(
            encoding="utf-8"
        )
        for value in ["TEST-ONLY-1", "TEST-ONLY-2", "TEST-ONLY-3"]
    )
    assert source_path.read_bytes() == original_bytes
    assert hashlib.sha256(source_path.read_bytes()).hexdigest() == original_hash
    assert (
        output / "statistical_results.csv"
    ).read_bytes() == (
        repeat_output / "statistical_results.csv"
    ).read_bytes()
    assert json.loads(
        (output / "reproducibility.json").read_text(encoding="utf-8")
    )["statistical_scope"] == "aggregate_descriptive_only"


def test_rejected_input_logs_reason_without_record_values(tmp_path: Path) -> None:
    source_path = tmp_path / "bad-test-only.csv"
    pd.DataFrame(
        {
            "record_id": ["PRIVATE-TEST-VALUE"],
            "measure": ["not-a-number"],
            "unexpected": ["PRIVATE-TEST-VALUE"],
        }
    ).to_csv(source_path, index=False)
    registry = DatasetRegistry(tmp_path / "registry.sqlite3")
    request = _request(source_path)

    with pytest.raises(IngestionError) as error:
        ingest_dataset(request, registry, catalog=_test_catalog())

    assert error.value.attempt_id
    attempts = registry.list_attempts()
    serialized = json.dumps(attempts)
    assert "unexpected_columns" in serialized
    assert "invalid_values" in serialized
    assert "PRIVATE-TEST-VALUE" not in serialized


def test_public_input_with_identifier_columns_is_rejected_and_logged(
    tmp_path: Path,
) -> None:
    source_path = tmp_path / "public-test-only.csv"
    _write_test_csv(source_path)
    registry = DatasetRegistry(tmp_path / "registry.sqlite3")

    with pytest.raises(IngestionError) as error:
        ingest_dataset(
            replace(_request(source_path), access_scope="public"),
            registry,
            catalog=_test_catalog(),
        )

    assert error.value.reason_code == "public_input_contains_identifier_columns"
    assert error.value.attempt_id
    dataset = registry.get_dataset("safe-test", "v1")
    assert dataset is not None
    assert dataset["validation_status"] == "FAIL"


def test_duplicate_dataset_version_is_rejected_and_logged(tmp_path: Path) -> None:
    source_path = tmp_path / "test-only.csv"
    _write_test_csv(source_path)
    registry = DatasetRegistry(tmp_path / "registry.sqlite3")
    request = _request(source_path)
    ingest_dataset(request, registry, catalog=_test_catalog())

    with pytest.raises(IngestionError) as error:
        ingest_dataset(request, registry, catalog=_test_catalog())

    assert error.value.reason_code == "dataset_version_already_registered"
    assert error.value.attempt_id
    attempts = registry.list_attempts()
    assert len(attempts) == 2
    assert {attempt["outcome"] for attempt in attempts} == {
        "accepted_pending_approval",
        "rejected",
    }
    assert any(
        "dataset_version_already_registered" in attempt["reason_codes"]
        for attempt in attempts
    )


def test_source_hash_change_blocks_analysis_and_records_failed_run(
    tmp_path: Path,
) -> None:
    source_path = tmp_path / "test-only.csv"
    _write_test_csv(source_path)
    registry = DatasetRegistry(tmp_path / "registry.sqlite3")
    ingest_dataset(_request(source_path), registry, catalog=_test_catalog())
    registry.approve_dataset(
        dataset_id="safe-test",
        version="v1",
        approver="TEST-ONLY reviewer",
        reason="Test source integrity gate.",
        acknowledge_warnings=True,
    )
    source_path.write_text(source_path.read_text(encoding="utf-8") + "\n", encoding="utf-8")

    with pytest.raises(AnalysisGateError, match="source_hash_mismatch_reingest_required"):
        run_approved_analysis(
            registry,
            dataset_id="safe-test",
            version="v1",
            output_root=tmp_path / "outputs",
            catalog=_test_catalog(),
        )


def test_excel_requires_sheet_selection_when_multiple_sheets_exist(
    tmp_path: Path,
) -> None:
    pytest.importorskip("openpyxl")
    path = tmp_path / "test-only.xlsx"
    with pd.ExcelWriter(path, engine="openpyxl") as writer:
        pd.DataFrame({"value": [1]}).to_excel(writer, sheet_name="first", index=False)
        pd.DataFrame({"value": [2]}).to_excel(writer, sheet_name="second", index=False)

    with pytest.raises(IngestionError, match="spreadsheet_sheet_must_be_selected"):
        _read_dataset(path, None)

    frame, selected = _read_dataset(path, "second")
    assert selected == "second"
    assert frame["value"].tolist() == [2]


def test_xls_ingestion_reads_an_existing_nonclinical_workbook(tmp_path: Path) -> None:
    pytest.importorskip("xlrd")
    candidates = (
        Path(statsmodels.__file__).parent
        / "datasets"
        / "macrodata"
        / "src"
        / "macrodata.xls"
    )
    source = candidates
    if not source.is_file():
        source = candidates / "macrodata.xls"
    if not source.is_file():
        pytest.skip("XLS fixture is not available in this environment")
    target = tmp_path / "nonclinical.xls"
    shutil.copyfile(source, target)

    frame, selected = _read_dataset(target, None)
    assert selected is not None
    assert len(frame) > 0


def test_excel_sheet_selection_is_registered_and_used_after_approval(
    tmp_path: Path,
) -> None:
    pytest.importorskip("openpyxl")
    path = tmp_path / "test-only-workbook.xlsx"
    selected_rows = pd.DataFrame(
        {
            "record_id": ["TEST-ONLY-1", "TEST-ONLY-2", "TEST-ONLY-3"],
            "measure": [1.0, 3.0, 5.0],
            "group": ["A", "B", "A"],
            "outcome": [0, 1, 0],
            "risk_label": ["x", "y", "x"],
        }
    )
    with pd.ExcelWriter(path, engine="openpyxl") as writer:
        selected_rows.to_excel(writer, sheet_name="selected", index=False)
        pd.DataFrame({"unrelated": [99]}).to_excel(
            writer, sheet_name="other", index=False
        )

    registry = DatasetRegistry(tmp_path / "registry.sqlite3")
    with pytest.raises(IngestionError) as error:
        ingest_dataset(
            _request(path),
            registry,
            catalog=_test_catalog(),
        )
    assert error.value.reason_code == "spreadsheet_sheet_must_be_selected"
    assert error.value.attempt_id

    request = replace(_request(path), sheet_name="selected")
    ingest_dataset(request, registry, catalog=_test_catalog())
    record = registry.get_dataset("safe-test", "v1")
    assert record is not None
    assert record["sheet_name"] == "selected"
    registry.approve_dataset(
        dataset_id="safe-test",
        version="v1",
        approver="TEST-ONLY reviewer",
        reason="Test selected worksheet persistence.",
        acknowledge_warnings=True,
    )
    output = run_approved_analysis(
        registry,
        dataset_id="safe-test",
        version="v1",
        output_root=tmp_path / "outputs",
        catalog=_test_catalog(),
    )
    result = pd.read_csv(output / "statistical_results.csv")
    assert result.loc[result["variable"] == "measure", "mean"].iloc[0] == pytest.approx(3)


def test_public_analysis_requires_explicit_identity_verification(
    tmp_path: Path,
) -> None:
    with pytest.raises(
        ValueError,
        match="verified_identity_and_environment_required",
    ):
        run_public_analysis(
            category="thyroid",
            dataset_id="test-study",
            version="v1",
            approver="TEST-ONLY maintainer",
            reason="Test-only approval",
            acknowledge_warnings=True,
            approval_identity_verified=False,
            dataset_root=tmp_path / "datasets" / "public-permitted",
            output_root=tmp_path / "outputs",
            registry_path=tmp_path / "registry.sqlite3",
        )


def test_manually_approved_public_analysis_writes_only_aggregate_outputs(
    tmp_path: Path,
) -> None:
    schema = load_schema_catalog()["schemas"]["thyroid"]["thyroid0387-corrected-v1"]
    role_by_column = {
        column: role
        for role, columns in schema["roles"].items()
        for column in columns
    }
    row = {}
    for column in schema["required_columns"]:
        if column in schema.get("allowed_values", {}):
            row[column] = schema["allowed_values"][column][0]
        elif column == "Diagnosis":
            row[column] = "-"
        elif role_by_column[column] == "continuous":
            row[column] = 1.0
    version_dir = (
        tmp_path / "datasets" / "public-permitted" / "thyroid"
        / "test-study" / "v1"
    )
    version_dir.mkdir(parents=True)
    source_path = version_dir / "source.csv"
    pd.DataFrame([row]).to_csv(source_path, index=False)
    (version_dir / "metadata.json").write_text(
        json.dumps(
            {
                "dataset_id": "test-study",
                "source": "TEST-ONLY fixture",
                "version": "v1",
                "acquired_date": "2026-01-10",
                "permission_status": "verified",
                "permission_reference": "TEST-ONLY permission",
                "schema_version": "thyroid0387-corrected-v1",
                "source_file": "source.csv",
                "expected_rows": 1,
            }
        ),
        encoding="utf-8",
    )

    output = run_public_analysis(
        category="thyroid",
        dataset_id="test-study",
        version="v1",
        approver="TEST-ONLY maintainer",
        reason="Test-only approval",
        acknowledge_warnings=True,
        approval_identity_verified=True,
        dataset_root=tmp_path / "datasets" / "public-permitted",
        output_root=tmp_path / "outputs",
        registry_path=tmp_path / "registry.sqlite3",
    )

    results = pd.read_csv(output / "statistical_results.csv")
    assert "age" in set(results["variable"])
    assert "Diagnosis" not in set(results["variable"])
    assert "Comment_Status" not in set(results["variable"])
    assert "source.csv" not in {file.name for file in output.iterdir()}
