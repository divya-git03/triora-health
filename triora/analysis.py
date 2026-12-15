"""Approval-gated, aggregate-only routing for registered dataset versions."""

from __future__ import annotations

import json
import platform
import re
import tempfile
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Mapping

import numpy as np
import pandas as pd

from triora.ingestion import (
    IDENTIFIER_NAME,
    LEAKAGE_NAME,
    IngestionError,
    _read_dataset,
    get_dataset_schema,
    load_schema_catalog,
    sha256_file,
    validate_frame,
)
from triora.registry import DatasetRegistry
from triora.research_analysis import build_research_analysis
from triora.row_classification import classify_adenomyosis_rows


class AnalysisGateError(RuntimeError):
    """Raised when an input is not eligible for an approved analysis run."""


def _column_roles(schema: Mapping[str, Any]) -> dict[str, str]:
    return {
        column: role
        for role, columns in schema["roles"].items()
        if role != "potential_leakage"
        for column in columns
    }


def _aggregate_statistics(
    frame: pd.DataFrame,
    schema: Mapping[str, Any],
    *,
    dataset_id: str,
    version: str,
    category: str,
) -> pd.DataFrame:
    roles = _column_roles(schema)
    excluded = set(
        schema["roles"].get("identifier", [])
        + schema["roles"].get("target_unvalidated", [])
        + schema["roles"].get("potential_leakage", [])
    )
    excluded.update(
        column for column in frame.columns
        if IDENTIFIER_NAME.search(str(column)) or LEAKAGE_NAME.search(str(column))
    )
    rows: list[dict[str, Any]] = []
    for column in schema["required_columns"]:
        role = roles[column]
        if column in excluded or column not in frame.columns:
            continue
        values = frame[column]
        missing_count = int(values.isna().sum())
        observed = values.dropna()
        base: dict[str, Any] = {
            "dataset_id": dataset_id,
            "version": version,
            "category": category,
            "variable": column,
            "variable_type": role,
            "n_observed": len(observed),
            "missing_count": missing_count,
            "missing_percentage": round(100 * missing_count / len(frame), 3)
            if len(frame) else 0.0,
            "category_value": "",
            "category_count": np.nan,
            "category_percentage": np.nan,
            "category_denominator": len(frame),
            "category_denominator_type": "all_rows",
            "mean": np.nan,
            "standard_deviation": np.nan,
            "median": np.nan,
            "iqr": np.nan,
            "minimum": np.nan,
            "maximum": np.nan,
        }
        if role in {"continuous", "count"}:
            numeric = pd.to_numeric(observed, errors="coerce").dropna()
            if len(numeric):
                q1, q3 = numeric.quantile([0.25, 0.75])
                base.update(
                    {
                        "mean": numeric.mean(),
                        "standard_deviation": numeric.std(ddof=1)
                        if len(numeric) > 1 else np.nan,
                        "median": numeric.median(),
                        "iqr": q3 - q1,
                        "minimum": numeric.min(),
                        "maximum": numeric.max(),
                    }
                )
            rows.append(base)
        else:
            counts = observed.astype("string").value_counts(dropna=False)
            if counts.empty:
                base["category_value"] = "MISSING"
                base["category_count"] = missing_count
                base["category_percentage"] = round(
                    100 * missing_count / len(frame), 3
                ) if len(frame) else 0.0
                base["n_observed"] = 0
                rows.append(base)
                continue
            for value, count in sorted(
                counts.items(), key=lambda item: str(item[0]).casefold()
            ):
                row = dict(base)
                row["category_value"] = str(value)
                row["category_count"] = int(count)
                row["category_percentage"] = round(
                    100 * count / len(frame), 3
                ) if len(frame) else 0.0
                rows.append(row)
            if missing_count:
                row = dict(base)
                row["category_value"] = "MISSING"
                row["category_count"] = missing_count
                row["category_percentage"] = round(
                    100 * missing_count / len(frame), 3
                ) if len(frame) else 0.0
                rows.append(row)
    return pd.DataFrame(rows)


def _build_report(
    *,
    dataset_id: str,
    version: str,
    category: str,
    run_id: str,
    source_hash: str,
    report: Mapping[str, Any],
) -> str:
    return f"""# TRIORA controlled research analysis

- Dataset: `{dataset_id}` (version `{version}`)
- Category: `{category}`
- Run ID: `{run_id}`
- Source SHA-256: `{source_hash}`
- Validation status: `{report['status']}`
- Rows: `{report['row_count']}`
- Schema version: `{report['schema_version']}`

## Quality review

- Exact duplicate rows: {report['duplicate_row_count']}
- Identifier columns detected (not exported as statistics): {", ".join(report['identifier_columns']) or "none"}
- Unvalidated target columns excluded: {", ".join(report['unvalidated_target_columns']) or "none"}
- Potential leakage columns excluded: {", ".join(report['potential_leakage_columns']) or "none"}
- Validation warnings: {", ".join(report['reason_codes']) or "none"}

## Statistical scope and limitations

This run contains aggregate descriptive summaries only. It does not merge datasets,
train a model, estimate diagnostic performance, or make a clinical-validity claim.
Categorical and ordinal fields are summarized as frequencies; only fields explicitly
typed as continuous or count in the approved schema receive numeric summaries.
Unvalidated targets, identifiers, and potential leakage fields are excluded.
Interpret results in light of the source, collection method, measurement units,
population, missingness, and permission documentation recorded in the local registry.
"""


def _read_approved_input(
    record: Mapping[str, Any],
    catalog: Mapping[str, Any],
) -> tuple[pd.DataFrame, dict[str, Any]]:
    source_path = Path(record["source_path"])
    current_hash = sha256_file(source_path)
    if current_hash != record["source_hash"]:
        raise AnalysisGateError("source_hash_mismatch_reingest_required")
    schema = get_dataset_schema(
        record["category"], record["schema_version"], catalog
    )
    try:
        frame, _ = _read_dataset(source_path, record["sheet_name"])
    except IngestionError as error:
        raise AnalysisGateError(error.reason_code) from error
    validation = validate_frame(
        frame,
        schema,
        schema_version=record["schema_version"],
        expected_rows=record["expected_rows"],
        category=record["category"],
    )
    if validation.status == "FAIL":
        raise AnalysisGateError("revalidation_failed_reingest_required")
    if sha256_file(source_path) != current_hash:
        raise AnalysisGateError("source_changed_during_analysis")
    if record["category"] == "adenomyosis":
        frame, classification = classify_adenomyosis_rows(frame)
        if classification.ambiguous:
            raise AnalysisGateError("adenomyosis_ambiguous_rows_rejected")
        if classification.duplicate_serials:
            raise AnalysisGateError("adenomyosis_duplicate_serials")
        if classification.duplicate_cr_numbers:
            raise AnalysisGateError("adenomyosis_duplicate_cr_numbers")
    return frame, validation.to_dict()


def run_approved_analysis(
    registry: DatasetRegistry,
    *,
    dataset_id: str,
    version: str,
    output_root: Path | str = Path("research_results/ingestion_runs"),
    catalog: Mapping[str, Any] | None = None,
) -> Path:
    record = registry.get_dataset(dataset_id, version)
    if record is None:
        raise AnalysisGateError("dataset_version_not_registered")
    if record["permission_status"] != "verified":
        raise AnalysisGateError("permission_not_verified")
    if record["validation_status"] == "FAIL":
        raise AnalysisGateError("validation_failed")
    if record["approval_status"] != "approved":
        raise AnalysisGateError("explicit_approval_required")
    if (
        record["validation_status"] == "WARNING"
        and not record["warnings_acknowledged"]
    ):
        raise AnalysisGateError("validation_warnings_not_acknowledged")
    if record["access_scope"] not in {"public", "controlled"}:
        raise AnalysisGateError("access_scope_not_approved")

    selected_catalog = catalog or load_schema_catalog()
    run_id = (
        datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
        + "-"
        + uuid.uuid4().hex[:8]
    )
    output_base = Path(output_root)
    safe_id = re.sub(r"[^A-Za-z0-9._-]", "_", dataset_id)
    safe_version = re.sub(r"[^A-Za-z0-9._-]", "_", version)
    run_directory = (
        output_base / record["category"] / safe_id / safe_version / run_id
    )

    try:
        frame, validation_report = _read_approved_input(
            record, selected_catalog
        )
        schema = get_dataset_schema(
            record["category"], record["schema_version"], selected_catalog
        )
        # A category-to-adapter route is explicit; adapters share the declared
        # schema-driven aggregation to avoid duplicating statistical logic.
        routes = {
            "pcos": _aggregate_statistics,
            "thyroid": _aggregate_statistics,
            "endometriosis": _aggregate_statistics,
            "adenomyosis": _aggregate_statistics,
        }
        try:
            adapter = routes[record["category"]]
        except KeyError as error:
            raise AnalysisGateError("no_analysis_route_for_category") from error
        results = adapter(
            frame,
            schema,
            dataset_id=dataset_id,
            version=version,
            category=record["category"],
        )
        integrated = build_research_analysis(
            frame,
            record["category"],
            dataset_id=dataset_id,
            version=version,
            schema=schema,
        )
        if not integrated.empty:
            results = integrated
        if sha256_file(Path(record["source_path"])) != record["source_hash"]:
            raise AnalysisGateError("source_changed_during_analysis")

        report_text = _build_report(
            dataset_id=dataset_id,
            version=version,
            category=record["category"],
            run_id=run_id,
            source_hash=record["source_hash"],
            report=validation_report,
        )
        metadata = {
            "analysis_version": "1",
            "dataset_id": dataset_id,
            "version": version,
            "category": record["category"],
            "schema_version": record["schema_version"],
            "source_sha256": record["source_hash"],
            "run_id": run_id,
            "executed_at_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "python_version": platform.python_version(),
            "pandas_version": pd.__version__,
            "validation": validation_report,
            "statistical_scope": "aggregate_descriptive_only",
            "warnings_acknowledged": record["warnings_acknowledged"],
            "acknowledged_warning_codes": record[
                "acknowledged_warning_codes"
            ],
            "approval_status": record["approval_status"],
            "approver_as_recorded": record["approved_by"],
            "approver_identity_verification": "not_performed_by_registry",
            "permission_status_as_recorded": record["permission_status"],
            "permission_reference_supplied": bool(
                record["permission_reference"]
            ),
            "permission_verification": "not_independently_performed_by_software",
        }

        run_directory.parent.mkdir(parents=True, exist_ok=True)
        if run_directory.exists():
            raise AnalysisGateError("run_directory_already_exists")
        with tempfile.TemporaryDirectory(
            prefix=".triora-ingestion-", dir=run_directory.parent
        ) as staging_name:
            staging = Path(staging_name)
            results.to_csv(staging / "statistical_results.csv", index=False)
            (staging / "data_quality_report.json").write_text(
                json.dumps(validation_report, indent=2, sort_keys=True),
                encoding="utf-8",
            )
            (staging / "reproducibility.json").write_text(
                json.dumps(metadata, indent=2, sort_keys=True),
                encoding="utf-8",
            )
            (staging / "research_report.md").write_text(
                report_text, encoding="utf-8"
            )
            staging.rename(run_directory)
        registry.record_run(
            run_id=run_id,
            dataset_id=dataset_id,
            version=version,
            source_hash=record["source_hash"],
            pipeline=record["category"],
            output_path=str(run_directory.resolve()),
            status="completed",
        )
        return run_directory
    except (AnalysisGateError, OSError, ValueError) as error:
        reason = (
            error.args[0]
            if isinstance(error, AnalysisGateError)
            else f"analysis_error:{type(error).__name__}"
        )
        registry.record_run(
            run_id=run_id,
            dataset_id=dataset_id,
            version=version,
            source_hash=record["source_hash"] or "",
            pipeline=record["category"],
            output_path=None,
            status="failed",
            reason_code=reason,
        )
        raise AnalysisGateError(reason) from error
