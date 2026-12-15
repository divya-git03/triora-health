from __future__ import annotations

import hashlib
import json
import sqlite3
from pathlib import Path

import pandas as pd
import pytest

import scripts.run_synthetic_demo as synthetic_demo
from triora.analysis import AnalysisGateError, run_approved_analysis
from triora.ingestion import (
    IngestionError,
    IngestionRequest,
    ingest_dataset,
    load_schema_catalog,
    validate_frame,
)
from triora.registry import DatasetRegistry
from triora.research_analysis import build_research_analysis
from notebooks.analysis.adenomyosis_cleaning import clean_adenomyosis_source


def _thyroid_frame() -> pd.DataFrame:
    schema = load_schema_catalog()["schemas"]["thyroid"][
        "thyroid0387-corrected-v1"
    ]
    roles = {
        column: role
        for role, columns in schema["roles"].items()
        for column in columns
    }
    row: dict[str, object] = {}
    for column in schema["required_columns"]:
        allowed = schema.get("allowed_values", {}).get(column)
        if allowed:
            row[column] = allowed[0]
        elif column == "Diagnosis":
            row[column] = "-"
        elif column == "Comment_Status":
            row[column] = "No_comment"
        elif roles[column] == "continuous":
            row[column] = 30.0 if column == "age" else 1.0
    frame = pd.DataFrame([row, row, row])
    frame["sex"] = ["F", "X-UNKNOWN-TEST", pd.NA]
    frame["on_thyroxine"] = ["t", "f", "unknown-test"]
    return frame


def _adenomyosis_schema() -> tuple[str, dict]:
    catalog = load_schema_catalog()
    schema_version = "adenomyosis-source-v1"
    return schema_version, catalog["schemas"]["adenomyosis"][schema_version]


def _adenomyosis_patient(schema: dict, serial: int, cr_number: int) -> dict:
    row = {
        column: "SYNTHETIC-CATEGORY"
        for column in schema["required_columns"]
    }
    row.update({
        "serial no.": serial,
        "cr no.": cr_number,
        "age": 40,
        "hemoglobin": 12.0,
    })
    for column in schema.get("allowed_values", {}):
        row[column] = schema["allowed_values"][column][0]
    return row


def _adenomyosis_request(source: Path, version: str) -> IngestionRequest:
    return IngestionRequest(
        dataset_id=f"synthetic-adenomyosis-{version}",
        category="adenomyosis",
        source_path=source,
        source="SYNTHETIC-ONLY test fixture",
        version=version,
        acquired_date="2026-01-01",
        permission_status="verified",
        access_scope="controlled",
        permission_reference="TEST-ONLY fixture; not a permission claim",
        schema_version="adenomyosis-source-v1",
        expected_rows=None,
    )


def test_thyroid_unknown_missing_and_known_categories_are_explicit() -> None:
    frame = _thyroid_frame()
    original = frame.copy(deep=True)
    schema = load_schema_catalog()["schemas"]["thyroid"][
        "thyroid0387-corrected-v1"
    ]

    validation = validate_frame(
        frame,
        schema,
        schema_version="thyroid0387-corrected-v1",
        category="thyroid",
    )
    results = build_research_analysis(
        frame,
        "thyroid",
        dataset_id="SYNTHETIC-THYROID",
        version="test",
        schema=schema,
    )

    assert validation.status == "WARNING"
    assert "unknown_categories" in validation.reason_codes
    assert validation.unknown_category_counts["sex"] == {
        "count": 1,
        "percentage": pytest.approx(33.333),
        "denominator": 3,
    }
    assert validation.invalid_value_counts == {}
    assert frame.equals(original)
    assert "X-UNKNOWN-TEST" not in json.dumps(validation.to_dict())

    sex_rows = results[results["variable"] == "sex"].set_index("category_value")
    assert sex_rows.loc["F", "category_count"] == 1
    assert sex_rows.loc["M", "category_count"] == 0
    assert sex_rows.loc["MISSING", "category_count"] == 1
    assert sex_rows.loc["UNKNOWN", "category_count"] == 1
    assert set(sex_rows["category_denominator"]) == {3}
    assert set(sex_rows["category_denominator_type"]) == {"all_rows"}
    assert "X-UNKNOWN-TEST" not in set(sex_rows.index)
    assert sex_rows["category_percentage"].sum() == pytest.approx(
        100.0, abs=0.002
    )


def test_unknown_values_in_non_thyroid_categories_remain_hard_failures() -> None:
    schema = {
        "required_columns": ["group"],
        "roles": {
            "identifier": [],
            "target_unvalidated": [],
            "continuous": [],
            "count": [],
            "categorical": ["group"],
            "ordinal": [],
            "potential_leakage": [],
        },
        "allowed_values": {"group": ["A", "B"]},
    }
    report = validate_frame(
        pd.DataFrame({"group": ["A", "UNKNOWN-TEST"]}),
        schema,
        schema_version="test-v1",
        category="pcos",
    )
    assert report.status == "FAIL"
    assert report.reason_codes == ["invalid_values"]


def test_thyroid_unknown_warning_requires_and_records_acknowledgement(
    tmp_path: Path,
) -> None:
    source = tmp_path / "synthetic-thyroid.csv"
    frame = _thyroid_frame()
    frame.to_csv(source, index=False)
    original_hash = hashlib.sha256(source.read_bytes()).hexdigest()
    registry = DatasetRegistry(tmp_path / "registry.sqlite3")
    request = IngestionRequest(
        dataset_id="synthetic-thyroid-ack",
        category="thyroid",
        source_path=source,
        source="SYNTHETIC-ONLY test fixture",
        version="1",
        acquired_date="2026-01-01",
        permission_status="verified",
        access_scope="controlled",
        permission_reference="TEST-ONLY fixture; not a permission claim",
        schema_version="thyroid0387-corrected-v1",
        expected_rows=3,
    )

    _, report = ingest_dataset(request, registry)
    assert report.status == "WARNING"
    with pytest.raises(ValueError, match="Warnings must be acknowledged explicitly"):
        registry.approve_dataset(
            dataset_id=request.dataset_id,
            version=request.version,
            approver="TEST-ONLY reviewer",
            reason="Synthetic test acknowledgement gate.",
            acknowledge_warnings=False,
        )
    with pytest.raises(AnalysisGateError, match="explicit_approval_required"):
        run_approved_analysis(
            registry,
            dataset_id=request.dataset_id,
            version=request.version,
            output_root=tmp_path / "outputs",
        )
    with sqlite3.connect(registry.path) as connection:
        connection.execute(
            "UPDATE dataset_registry SET approval_status = 'approved' "
            "WHERE dataset_id = ? AND version = ?",
            (request.dataset_id, request.version),
        )
    with pytest.raises(
        AnalysisGateError,
        match="validation_warnings_not_acknowledged",
    ):
        run_approved_analysis(
            registry,
            dataset_id=request.dataset_id,
            version=request.version,
            output_root=tmp_path / "outputs",
        )
    with sqlite3.connect(registry.path) as connection:
        connection.execute(
            "UPDATE dataset_registry SET approval_status = 'pending' "
            "WHERE dataset_id = ? AND version = ?",
            (request.dataset_id, request.version),
        )

    registry.approve_dataset(
        dataset_id=request.dataset_id,
        version=request.version,
        approver="TEST-ONLY reviewer",
        reason="Synthetic test acknowledgement gate.",
        acknowledge_warnings=True,
    )
    record = registry.get_dataset(request.dataset_id, request.version)
    assert record is not None
    assert record["warnings_acknowledged"] is True
    assert "unknown_categories" in record["acknowledged_warning_codes"]
    listed = registry.list_datasets()
    assert listed[0]["warnings_acknowledged"] is True
    assert "unknown_categories" in listed[0]["acknowledged_warning_codes"]

    output = run_approved_analysis(
        registry,
        dataset_id=request.dataset_id,
        version=request.version,
        output_root=tmp_path / "outputs",
    )
    results = pd.read_csv(output / "statistical_results.csv")
    sex_unknown = results[
        (results["variable"] == "sex")
        & (results["category_value"] == "UNKNOWN")
    ].iloc[0]
    assert sex_unknown["category_count"] == 1
    assert sex_unknown["category_denominator"] == 3
    metadata = json.loads(
        (output / "reproducibility.json").read_text(encoding="utf-8")
    )
    assert metadata["warnings_acknowledged"] is True
    assert "unknown_categories" in metadata["acknowledged_warning_codes"]
    assert metadata["approval_status"] == "approved"
    assert (
        metadata["approver_identity_verification"]
        == "not_performed_by_registry"
    )
    assert metadata["permission_status_as_recorded"] == "verified"
    assert metadata["permission_reference_supplied"] is True
    assert hashlib.sha256(source.read_bytes()).hexdigest() == original_hash


def test_pcos_target_comparisons_are_neutral_and_exploratory() -> None:
    frame = pd.DataFrame({
        "PCOS (Y/N)": [0, 0, 1, 1],
        "BMI": [20, 21, 30, 31],
        "Pulse rate(bpm)": [70, 72, 80, 82],
    })
    results = build_research_analysis(
        frame,
        "pcos",
        dataset_id="SYNTHETIC-PCOS",
        version="test",
    )
    comparison = results[
        results["analysis_type"] == "exploratory_target_group_comparison"
    ].iloc[0]
    assert bool(comparison["exploratory"])
    assert "source label" in comparison["method"].casefold()
    assert "unvalidated" in comparison["method"].casefold()
    assert "group 1 minus group 0" == comparison["effect_size_direction"]
    assert comparison["median"] == pytest.approx(10.0)
    assert comparison["effect_size"] == pytest.approx(1.0)


def test_pcos_categorical_frequency_retains_missing_and_all_row_denominator() -> None:
    frame = pd.DataFrame({
        "PCOS (Y/N)": [0, 1, 1],
        "Pulse rate(bpm)": [70, 72, 80],
        "Pregnant(Y/N)": [0, 1, pd.NA],
    })
    results = build_research_analysis(
        frame,
        "pcos",
        dataset_id="SYNTHETIC-PCOS-CATEGORIES",
        version="test",
    )
    rows = results[
        (results["variable"] == "Pregnant(Y/N)")
        & (results["analysis_type"] == "categorical_frequency")
    ]
    assert set(rows["category_value"]) == {"0", "1", "MISSING"}
    assert set(rows["category_denominator"]) == {3}
    assert set(rows["category_denominator_type"]) == {"all_rows"}
    assert rows["category_count"].sum() == 3


def test_pcos_source_label_comparison_accepts_numeric_strings() -> None:
    frame = pd.DataFrame({
        "PCOS (Y/N)": ["0", "0", "1", "1"],
        "Pulse rate(bpm)": ["70", "72", "80", "82"],
    })
    results = build_research_analysis(
        frame,
        "pcos",
        dataset_id="SYNTHETIC-PCOS-STRING-LABEL",
        version="test",
    )
    comparison = results[
        results["analysis_type"] == "exploratory_target_group_comparison"
    ]
    assert len(comparison) == 1
    assert comparison.iloc[0]["n"] == 4
    assert comparison.iloc[0]["median"] == pytest.approx(10.0)


def test_adenomyosis_accepted_source_reaches_analysis_without_nonpatient_rows(
    tmp_path: Path,
) -> None:
    schema_version, schema = _adenomyosis_schema()
    patient = _adenomyosis_patient(schema, 1, 101)
    glossary = dict.fromkeys(schema["required_columns"], pd.NA)
    glossary["hypothyroidism"] = "SYNTHETIC-GLOSSARY"
    blank = dict.fromkeys(schema["required_columns"], pd.NA)
    source = tmp_path / "synthetic-adenomyosis-accepted.csv"
    pd.DataFrame([patient, glossary, blank]).to_csv(source, index=False)
    original_hash = hashlib.sha256(source.read_bytes()).hexdigest()
    registry = DatasetRegistry(tmp_path / "registry.sqlite3")
    request = _adenomyosis_request(source, "accepted")

    _, report = ingest_dataset(request, registry)
    assert report.status == "WARNING"
    assert report.row_classification["eligible"] == 1
    assert report.row_classification["glossary"] == 1
    assert report.row_classification["blank"] == 1
    registry.approve_dataset(
        dataset_id=request.dataset_id,
        version=request.version,
        approver="TEST-ONLY reviewer",
        reason="Synthetic end-to-end test.",
        acknowledge_warnings=True,
    )
    output = run_approved_analysis(
        registry,
        dataset_id=request.dataset_id,
        version=request.version,
        output_root=tmp_path / "outputs",
    )

    results = pd.read_csv(output / "statistical_results.csv")
    assert set(results["variable"]).isdisjoint({"serial no.", "cr no."})
    assert results.loc[results["variable"] == "age", "n"].iloc[0] == 1
    assert hashlib.sha256(source.read_bytes()).hexdigest() == original_hash


def test_adenomyosis_categorical_fields_use_frequency_not_continuous_statistics() -> None:
    _, schema = _adenomyosis_schema()
    frame = pd.DataFrame([
        _adenomyosis_patient(schema, 1, 101),
        _adenomyosis_patient(schema, 2, 102),
    ])
    frame["parity"] = ["0", "2"]
    frame["HMB duration"] = ["3 months", pd.NA]

    results = build_research_analysis(
        frame,
        "adenomyosis",
        dataset_id="SYNTHETIC-ADENOMYOSIS-CATEGORIES",
        version="test",
        schema=schema,
    )
    parity = results[results["variable"] == "parity"]
    assert set(parity["analysis_type"]) == {"categorical_frequency"}
    assert set(parity["category_value"]) == {"0", "2"}
    assert set(parity["category_denominator"]) == {2}

    hmb = results[results["variable"] == "HMB duration"]
    assert set(hmb["analysis_type"]) == {"categorical_frequency"}
    assert set(hmb["category_value"]) == {"3 months", "MISSING"}
    assert hmb.loc[
        hmb["category_value"] == "MISSING", "category_count"
    ].iloc[0] == 1


def test_adenomyosis_ambiguous_source_is_rejected_without_downstream_output(
    tmp_path: Path,
) -> None:
    schema_version, schema = _adenomyosis_schema()
    patient = _adenomyosis_patient(schema, 1, 101)
    ambiguous = dict.fromkeys(schema["required_columns"], pd.NA)
    ambiguous["age"] = 42
    ambiguous["hypothyroidism"] = "SYNTHETIC-AMBIGUOUS"
    source = tmp_path / "synthetic-adenomyosis-ambiguous.csv"
    pd.DataFrame([patient, ambiguous]).to_csv(source, index=False)
    original_hash = hashlib.sha256(source.read_bytes()).hexdigest()
    registry = DatasetRegistry(tmp_path / "registry.sqlite3")
    request = _adenomyosis_request(source, "ambiguous")

    with pytest.raises(IngestionError) as error:
        ingest_dataset(request, registry)
    assert error.value.reason_code == "adenomyosis_ambiguous_rows_rejected"
    attempts = json.dumps(registry.list_attempts())
    assert "adenomyosis_ambiguous_rows_rejected" in attempts
    assert "SYNTHETIC-AMBIGUOUS" not in attempts
    with pytest.raises(ValueError, match="failed dataset"):
        registry.approve_dataset(
            dataset_id=request.dataset_id,
            version=request.version,
            approver="TEST-ONLY reviewer",
            reason="Must reject ambiguous fixture.",
            acknowledge_warnings=True,
        )
    with pytest.raises(AnalysisGateError, match="validation_failed"):
        run_approved_analysis(
            registry,
            dataset_id=request.dataset_id,
            version=request.version,
            output_root=tmp_path / "outputs",
        )
    assert not (tmp_path / "outputs").exists()
    assert hashlib.sha256(source.read_bytes()).hexdigest() == original_hash


@pytest.mark.parametrize(
    ("duplicate_column", "reason_code"),
    [
        ("serial no.", "adenomyosis_duplicate_serials"),
        ("cr no.", "adenomyosis_duplicate_cr_numbers"),
    ],
)
def test_adenomyosis_duplicate_identifiers_are_rejected_end_to_end(
    tmp_path: Path,
    duplicate_column: str,
    reason_code: str,
) -> None:
    _, schema = _adenomyosis_schema()
    first = _adenomyosis_patient(schema, 1, 101)
    second = _adenomyosis_patient(schema, 2, 102)
    second[duplicate_column] = first[duplicate_column]
    source = tmp_path / f"synthetic-adenomyosis-{duplicate_column.replace(' ', '-')}.csv"
    pd.DataFrame([first, second]).to_csv(source, index=False)
    original_hash = hashlib.sha256(source.read_bytes()).hexdigest()
    registry = DatasetRegistry(tmp_path / "registry.sqlite3")
    request = _adenomyosis_request(
        source,
        "duplicate-" + duplicate_column.replace(" ", "-").replace(".", ""),
    )

    with pytest.raises(IngestionError) as error:
        ingest_dataset(request, registry)
    assert error.value.reason_code == reason_code
    assert reason_code in json.dumps(registry.list_attempts())
    assert not (tmp_path / "outputs").exists()
    assert hashlib.sha256(source.read_bytes()).hexdigest() == original_hash


def test_legacy_cleaner_requires_explicit_outputs_and_preserves_source(
    tmp_path: Path,
) -> None:
    _, schema = _adenomyosis_schema()
    patient = _adenomyosis_patient(schema, 1, 101)
    glossary = dict.fromkeys(schema["required_columns"], pd.NA)
    glossary["hypothyroidism"] = "SYNTHETIC-GLOSSARY"
    blank = dict.fromkeys(schema["required_columns"], pd.NA)
    source = tmp_path / "synthetic-legacy-source.csv"
    pd.DataFrame([patient, glossary, blank]).to_csv(source, index=False)
    original_hash = hashlib.sha256(source.read_bytes()).hexdigest()
    output = tmp_path / "explicit-derived.csv"
    missing_report = tmp_path / "explicit-missing.csv"

    classification = clean_adenomyosis_source(
        source,
        output,
        missing_report,
    )

    cleaned = pd.read_csv(output)
    assert classification.eligible == 1
    assert {"serial no.", "cr no."}.isdisjoint(cleaned.columns)
    assert len(cleaned) == 1
    assert "variable" in pd.read_csv(missing_report).columns
    assert hashlib.sha256(source.read_bytes()).hexdigest() == original_hash


@pytest.mark.parametrize(
    ("records", "reason"),
    [
        ("ambiguous", "adenomyosis_ambiguous_rows_rejected"),
        ("duplicate_serial", "adenomyosis_duplicate_serials"),
        ("duplicate_cr", "adenomyosis_duplicate_cr_numbers"),
    ],
)
def test_legacy_cleaner_fails_closed_before_writing(
    tmp_path: Path,
    records: str,
    reason: str,
) -> None:
    _, schema = _adenomyosis_schema()
    first = _adenomyosis_patient(schema, 1, 101)
    if records == "ambiguous":
        ambiguous = dict.fromkeys(schema["required_columns"], pd.NA)
        ambiguous["age"] = 42
        ambiguous["hypothyroidism"] = "SYNTHETIC-AMBIGUOUS"
        frame = pd.DataFrame([first, ambiguous])
    else:
        second = _adenomyosis_patient(schema, 2, 102)
        second["serial no." if records == "duplicate_serial" else "cr no."] = (
            first["serial no." if records == "duplicate_serial" else "cr no."]
        )
        frame = pd.DataFrame([first, second])
    source = tmp_path / f"synthetic-cleaner-{records}.csv"
    frame.to_csv(source, index=False)
    original_hash = hashlib.sha256(source.read_bytes()).hexdigest()
    output = tmp_path / f"{records}-derived.csv"
    missing_report = tmp_path / f"{records}-missing.csv"

    with pytest.raises(ValueError, match=reason):
        clean_adenomyosis_source(source, output, missing_report)

    assert not output.exists()
    assert not missing_report.exists()
    assert hashlib.sha256(source.read_bytes()).hexdigest() == original_hash


def test_legacy_cleaner_refuses_in_place_and_existing_outputs(
    tmp_path: Path,
) -> None:
    _, schema = _adenomyosis_schema()
    source = tmp_path / "synthetic-cleaner-source.csv"
    pd.DataFrame([_adenomyosis_patient(schema, 1, 101)]).to_csv(
        source, index=False
    )
    original_hash = hashlib.sha256(source.read_bytes()).hexdigest()

    with pytest.raises(ValueError, match="refusing_in_place_or_source_output"):
        clean_adenomyosis_source(source, source, tmp_path / "missing.csv")

    output = tmp_path / "already-exists.csv"
    output.write_text("KEEP", encoding="utf-8")
    with pytest.raises(FileExistsError, match="derived_output_exists"):
        clean_adenomyosis_source(
            source,
            output,
            tmp_path / "missing.csv",
        )
    assert output.read_text(encoding="utf-8") == "KEEP"
    assert hashlib.sha256(source.read_bytes()).hexdigest() == original_hash


def test_legacy_cleaner_does_not_create_output_directories(
    tmp_path: Path,
) -> None:
    _, schema = _adenomyosis_schema()
    source = tmp_path / "synthetic-cleaner-source.csv"
    pd.DataFrame([_adenomyosis_patient(schema, 1, 101)]).to_csv(
        source, index=False
    )
    output_parent = tmp_path / "must-not-be-created"

    with pytest.raises(
        FileNotFoundError,
        match="derived_output_parent_must_exist",
    ):
        clean_adenomyosis_source(
            source,
            output_parent / "derived.csv",
            output_parent / "missing.csv",
        )

    assert not output_parent.exists()


def test_legacy_approved_warning_without_acknowledgement_is_blocked(
    tmp_path: Path,
) -> None:
    database = tmp_path / "legacy-registry.sqlite3"
    with sqlite3.connect(database) as connection:
        connection.execute(
            """
            CREATE TABLE dataset_registry (
                dataset_id TEXT NOT NULL,
                version TEXT NOT NULL,
                category TEXT NOT NULL,
                source TEXT NOT NULL,
                source_path TEXT NOT NULL,
                acquired_date TEXT NOT NULL,
                permission_status TEXT NOT NULL,
                access_scope TEXT NOT NULL,
                permission_reference TEXT,
                schema_version TEXT NOT NULL,
                expected_rows INTEGER,
                source_hash TEXT,
                validation_status TEXT NOT NULL,
                approval_status TEXT NOT NULL,
                validation_report_json TEXT NOT NULL,
                approved_by TEXT,
                approval_reason TEXT,
                created_at TEXT NOT NULL,
                approved_at TEXT,
                PRIMARY KEY (dataset_id, version)
            )
            """
        )
        connection.execute(
            """
            INSERT INTO dataset_registry (
                dataset_id, version, category, source, source_path,
                acquired_date, permission_status, access_scope,
                permission_reference, schema_version, expected_rows,
                source_hash, validation_status, approval_status,
                validation_report_json, approved_by, approval_reason,
                created_at, approved_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                "legacy-warning",
                "1",
                "thyroid",
                "TEST-ONLY",
                str(tmp_path / "does-not-exist.csv"),
                "2026-01-01",
                "verified",
                "controlled",
                "TEST-ONLY",
                "thyroid0387-corrected-v1",
                1,
                "TEST-ONLY",
                "WARNING",
                "approved",
                json.dumps({"reason_codes": ["unknown_categories"]}),
                "TEST-ONLY",
                "legacy approval without acknowledgement metadata",
                "2026-01-01T00:00:00+00:00",
                "2026-01-01T00:00:00+00:00",
            ),
        )

    registry = DatasetRegistry(database)
    record = registry.get_dataset("legacy-warning", "1")
    assert record is not None
    assert record["warnings_acknowledged"] is False
    assert record["acknowledged_warning_codes"] == []
    with pytest.raises(
        AnalysisGateError,
        match="validation_warnings_not_acknowledged",
    ):
        run_approved_analysis(
            registry,
            dataset_id="legacy-warning",
            version="1",
            output_root=tmp_path / "outputs",
        )


def test_synthetic_demo_never_uses_genuine_approval_or_analysis_route(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    def fail_if_called(*args, **kwargs) -> None:
        raise AssertionError("synthetic demo invoked a genuine approval route")

    monkeypatch.setattr(DatasetRegistry, "approve_dataset", fail_if_called)
    monkeypatch.setattr(
        synthetic_demo,
        "run_approved_analysis",
        fail_if_called,
        raising=False,
    )

    manifest = synthetic_demo.run_synthetic_demo(tmp_path / "synthetic-demo")

    assert all(
        item["approval_status"] == "not_approved_synthetic_only"
        for item in manifest["categories"]
    )
    assert all(
        item["permission_status"] == "not_applicable_generated_fixture"
        for item in manifest["categories"]
    )
