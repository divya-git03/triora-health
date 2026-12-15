"""Read-only ingestion, schema validation, and explicit approval gates."""

from __future__ import annotations

import csv
import hashlib
import json
import math
import re
import sqlite3
from dataclasses import asdict, dataclass, replace
from datetime import date
from pathlib import Path
from typing import Any, Mapping

import pandas as pd

from triora.registry import DatasetRegistry
from triora.row_classification import classify_adenomyosis_rows


PERMISSION_STATUSES = {"verified", "pending", "denied", "unknown"}
ACCESS_SCOPES = {"public", "controlled", "unknown"}
IDENTIFIER_NAME = re.compile(
    r"(^|[^a-z])(?:patient|person|subject|record|medical|clinical|serial|cr)"
    r"(?:[^a-z].*)?(?:id|no|number|identifier|ref)?($|[^a-z])|"
    r"(^|[^a-z])(?:mrn|nhs|ssn|email|phone|telephone|address|dob)([^a-z]|$)",
    re.IGNORECASE,
)
LEAKAGE_NAME = re.compile(
    r"(diagnos|disease|stage|outcome|target|label|comment.?status)",
    re.IGNORECASE,
)


class IngestionError(RuntimeError):
    """A safe, non-row-bearing ingestion failure."""

    def __init__(self, reason_code: str, attempt_id: str | None = None) -> None:
        self.reason_code = reason_code
        self.attempt_id = attempt_id
        super().__init__(reason_code)


@dataclass(frozen=True)
class IngestionRequest:
    dataset_id: str
    category: str
    source_path: Path
    source: str
    version: str
    acquired_date: str
    permission_status: str
    access_scope: str
    schema_version: str
    permission_reference: str | None = None
    expected_rows: int | None = None
    sheet_name: str | None = None


@dataclass(frozen=True)
class ValidationReport:
    status: str
    row_count: int
    column_count: int
    schema_version: str
    schema_changes: dict[str, list[str]]
    missingness: dict[str, dict[str, float | int]]
    invalid_value_counts: dict[str, int]
    unknown_category_counts: dict[str, dict[str, float | int]]
    duplicate_row_count: int
    repeated_identifier_counts: dict[str, int]
    identifier_columns: list[str]
    unvalidated_target_columns: list[str]
    potential_leakage_columns: list[str]
    reason_codes: list[str]
    row_classification: dict[str, Any] | None = None

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def sha256_file(path: Path, chunk_size: int = 1024 * 1024) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as source_file:
        while chunk := source_file.read(chunk_size):
            digest.update(chunk)
    return digest.hexdigest()


def load_schema_catalog(path: Path | None = None) -> dict[str, Any]:
    catalog_path = path or Path(__file__).parent / "config" / "dataset_schemas.json"
    try:
        catalog = json.loads(catalog_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        raise ValueError("schema_catalog_unreadable") from error
    validate_schema_catalog(catalog)
    return catalog


def validate_schema_catalog(catalog: Mapping[str, Any]) -> None:
    schemas = catalog.get("schemas")
    if not isinstance(schemas, Mapping) or not schemas:
        raise ValueError("schema_catalog_empty")
    role_names = {
        "identifier",
        "target_unvalidated",
        "continuous",
        "count",
        "categorical",
        "ordinal",
        "potential_leakage",
    }
    for category, versions in schemas.items():
        if not isinstance(versions, Mapping) or not versions:
            raise ValueError(f"schema_versions_missing:{category}")
        for version, schema in versions.items():
            if not isinstance(schema, Mapping):
                raise ValueError(f"schema_invalid:{category}:{version}")
            columns = schema.get("required_columns")
            roles = schema.get("roles")
            if not isinstance(columns, list) or not columns:
                raise ValueError(f"required_columns_missing:{category}:{version}")
            if len(columns) != len(set(columns)):
                raise ValueError(f"duplicate_required_column:{category}:{version}")
            if not isinstance(roles, Mapping):
                raise ValueError(f"roles_missing:{category}:{version}")
            if set(roles) != role_names:
                raise ValueError(f"role_names_invalid:{category}:{version}")
            primary_assigned: list[str] = []
            for role, names in roles.items():
                if not isinstance(names, list):
                    raise ValueError(f"role_columns_invalid:{category}:{version}:{role}")
                if role != "potential_leakage":
                    primary_assigned.extend(names)
            if len(primary_assigned) != len(set(primary_assigned)):
                raise ValueError(f"column_role_duplicated:{category}:{version}")
            if set(primary_assigned) != set(columns):
                raise ValueError(f"column_role_coverage_invalid:{category}:{version}")
            if not set(roles["potential_leakage"]).issubset(columns):
                raise ValueError(f"leakage_column_unknown:{category}:{version}")
            if len(roles["potential_leakage"]) != len(set(roles["potential_leakage"])):
                raise ValueError(f"leakage_column_duplicated:{category}:{version}")
            for column, values in schema.get("allowed_values", {}).items():
                if column not in columns or not isinstance(values, list):
                    raise ValueError(f"allowed_values_invalid:{category}:{version}:{column}")
            for column, pattern in schema.get("patterns", {}).items():
                if column not in columns or not isinstance(pattern, str):
                    raise ValueError(f"pattern_invalid:{category}:{version}:{column}")
                try:
                    re.compile(pattern)
                except re.error as error:
                    raise ValueError(f"pattern_invalid:{category}:{version}:{column}") from error


def get_dataset_schema(
    category: str,
    schema_version: str,
    catalog: Mapping[str, Any] | None = None,
) -> dict[str, Any]:
    selected_catalog = catalog or load_schema_catalog()
    try:
        return selected_catalog["schemas"][category][schema_version]
    except KeyError as error:
        raise ValueError("unknown_category_or_schema_version") from error


def _safe_text(value: Any, limit: int) -> str:
    return value[:limit] if isinstance(value, str) else ""


def _validate_request(request: IngestionRequest) -> list[str]:
    reasons: list[str] = []
    safe_id = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,63}$")
    if not isinstance(request.dataset_id, str) or not safe_id.fullmatch(request.dataset_id):
        reasons.append("invalid_dataset_id")
    if not isinstance(request.version, str) or not safe_id.fullmatch(request.version):
        reasons.append("invalid_dataset_version")
    if (
        not isinstance(request.category, str)
        or not request.category
        or not request.category.isascii()
    ):
        reasons.append("invalid_category")
    if not isinstance(request.source, str) or not request.source.strip():
        reasons.append("source_description_required")
    if (
        not isinstance(request.permission_status, str)
        or request.permission_status not in PERMISSION_STATUSES
    ):
        reasons.append("invalid_permission_status")
    if not isinstance(request.access_scope, str) or request.access_scope not in ACCESS_SCOPES:
        reasons.append("invalid_access_scope")
    if request.permission_status == "verified" and (
        not isinstance(request.permission_reference, str)
        or not request.permission_reference.strip()
    ):
        reasons.append("permission_reference_required")
    if not isinstance(request.schema_version, str) or not request.schema_version:
        reasons.append("invalid_schema_version")
    if request.expected_rows is not None and (
        not isinstance(request.expected_rows, int)
        or isinstance(request.expected_rows, bool)
        or request.expected_rows < 1
    ):
        reasons.append("invalid_expected_row_count")
    try:
        date.fromisoformat(request.acquired_date)
    except (TypeError, ValueError):
        reasons.append("invalid_acquired_date")
    return reasons


def _read_dataset(path: Path, sheet_name: str | None) -> tuple[pd.DataFrame, str | None]:
    if not path.is_file():
        raise IngestionError("source_file_missing")
    suffix = path.suffix.lower()
    if suffix == ".csv":
        try:
            with path.open("r", encoding="utf-8-sig", newline="") as source_file:
                header = next(csv.reader(source_file), [])
        except UnicodeDecodeError:
            with path.open("r", encoding="latin1", newline="") as source_file:
                header = next(csv.reader(source_file), [])
        stripped_header = [str(column).strip() for column in header]
        if len(stripped_header) != len(set(stripped_header)):
            raise IngestionError("duplicate_source_headers")
        try:
            frame = pd.read_csv(path, engine="python", encoding="utf-8-sig")
        except UnicodeDecodeError:
            frame = pd.read_csv(path, engine="python", encoding="latin1")
        return frame, None
    if suffix in {".xlsx", ".xls"}:
        try:
            workbook = pd.ExcelFile(path)
        except (ImportError, ValueError, OSError) as error:
            raise IngestionError("spreadsheet_unreadable") from error
        with workbook:
            if sheet_name is None:
                if len(workbook.sheet_names) != 1:
                    raise IngestionError("spreadsheet_sheet_must_be_selected")
                sheet_name = workbook.sheet_names[0]
            if sheet_name not in workbook.sheet_names:
                raise IngestionError("spreadsheet_sheet_not_found")
            try:
                frame = pd.read_excel(workbook, sheet_name=sheet_name)
            except (ImportError, ValueError, OSError) as error:
                raise IngestionError("spreadsheet_unreadable") from error
        return frame, sheet_name
    raise IngestionError("unsupported_file_format")


def _normalize_value(value: Any) -> str:
    if pd.isna(value):
        return ""
    if isinstance(value, (int, float)) and math.isfinite(float(value)):
        if float(value).is_integer():
            return str(int(value))
    return str(value).strip().casefold()


def validate_frame(
    frame: pd.DataFrame,
    schema: Mapping[str, Any],
    *,
    schema_version: str,
    expected_rows: int | None = None,
    category: str | None = None,
) -> ValidationReport:
    row_classification: dict[str, Any] | None = None
    classification_reasons: list[str] = []
    source_row_count = len(frame)
    if category == "adenomyosis":
        frame, classification = classify_adenomyosis_rows(frame)
        row_classification = classification.to_dict()
        if classification.ambiguous:
            classification_reasons.append("adenomyosis_ambiguous_rows_rejected")
        if classification.glossary or classification.blank:
            classification_reasons.append("adenomyosis_nonpatient_rows_excluded")
        if classification.duplicate_serials:
            classification_reasons.append("adenomyosis_duplicate_serials")
        if classification.duplicate_cr_numbers:
            classification_reasons.append("adenomyosis_duplicate_cr_numbers")

    expected = list(schema["required_columns"])
    clean_columns = [str(column).strip() for column in frame.columns]
    duplicate_columns = sorted(
        {column for column in clean_columns if clean_columns.count(column) > 1}
    )
    normalized = frame.copy()
    normalized.columns = clean_columns

    expected_set = set(expected)
    actual_set = set(clean_columns)
    missing_columns = sorted(expected_set - actual_set)
    unexpected_columns = sorted(actual_set - expected_set)
    schema_changes = {
        "missing_columns": missing_columns,
        "unexpected_columns": unexpected_columns,
        "duplicate_columns": duplicate_columns,
    }

    roles: Mapping[str, list[str]] = schema["roles"]
    role_by_column = {
        column: role
        for role, columns in roles.items()
        if role != "potential_leakage"
        for column in columns
    }
    invalid_value_counts: dict[str, int] = {}
    unknown_category_counts: dict[str, dict[str, float | int]] = {}
    missingness: dict[str, dict[str, float | int]] = {}
    repeated_identifiers: dict[str, int] = {}
    reason_codes: list[str] = list(classification_reasons)
    if not len(normalized):
        reason_codes.append("empty_dataset")
    if missing_columns:
        reason_codes.append("required_columns_missing")
    if unexpected_columns:
        reason_codes.append("unexpected_columns")
    if duplicate_columns:
        reason_codes.append("duplicate_columns")
    validation_row_count = source_row_count if category == "adenomyosis" else len(normalized)
    if expected_rows is not None and validation_row_count != expected_rows:
        reason_codes.append("unexpected_row_count")

    id_columns = sorted(
        set(roles.get("identifier", []))
        | {
            column for column in clean_columns
            if IDENTIFIER_NAME.search(column)
        }
    )
    targets = sorted(roles.get("target_unvalidated", []))
    potential_leakage = sorted(
        set(roles.get("potential_leakage", []))
        | {
            column for column in clean_columns
            if LEAKAGE_NAME.search(column)
        }
    )

    for column in expected:
        if column not in normalized.columns:
            continue
        series = normalized[column]
        missing_count = int(series.isna().sum())
        missingness[column] = {
            "count": missing_count,
            "percentage": round(100 * missing_count / len(normalized), 3)
            if len(normalized) else 0.0,
        }
        role = role_by_column[column]
        if role in {"continuous", "count", "ordinal"}:
            numeric = pd.to_numeric(series, errors="coerce")
            invalid = int((series.notna() & numeric.isna()).sum())
            if numeric.notna().any():
                invalid += int((numeric.notna() & ~numeric.map(
                    lambda value: math.isfinite(float(value))
                )).sum())
            if category == "thyroid" and column == "age":
                invalid += int(
                    (numeric.notna() & ((numeric < 0) | (numeric > 120))).sum()
                )
            if invalid:
                invalid_value_counts[column] = invalid
        allowed_values = schema.get("allowed_values", {}).get(column)
        if allowed_values is not None:
            allowed = {_normalize_value(value) for value in allowed_values}
            invalid = sum(
                1 for value in series
                if not pd.isna(value) and _normalize_value(value) not in allowed
            )
            if invalid:
                if category == "thyroid" and role == "categorical":
                    unknown_category_counts[column] = {
                        "count": invalid,
                        "percentage": round(
                            100 * invalid / len(normalized), 3
                        ) if len(normalized) else 0.0,
                        "denominator": len(normalized),
                    }
                else:
                    invalid_value_counts[column] = invalid
        pattern = schema.get("patterns", {}).get(column)
        if pattern:
            matcher = re.compile(pattern)
            invalid = sum(
                1 for value in series
                if not pd.isna(value) and not matcher.fullmatch(str(value).strip())
            )
            if invalid:
                invalid_value_counts[column] = invalid
        if role == "identifier":
            repeated_identifiers[column] = int(
                series.dropna().duplicated(keep=False).sum()
            )

    if invalid_value_counts:
        reason_codes.append("invalid_values")
    if unknown_category_counts:
        reason_codes.append("unknown_categories")
    duplicate_rows = int(normalized.duplicated().sum())
    if duplicate_rows:
        reason_codes.append("duplicate_rows")
    if any(repeated_identifiers.values()):
        reason_codes.append("repeated_identifiers")
    if any(item["count"] for item in missingness.values()):
        reason_codes.append("missing_values")
    if id_columns:
        reason_codes.append("identifier_columns_present")
    if targets:
        reason_codes.append("unvalidated_target_columns_present")
    if potential_leakage:
        reason_codes.append("potential_leakage_columns_present")

    fail_reasons = {
        "empty_dataset", "required_columns_missing", "unexpected_columns",
        "duplicate_columns", "unexpected_row_count", "invalid_values",
        "adenomyosis_ambiguous_rows_rejected",
        "adenomyosis_duplicate_serials",
        "adenomyosis_duplicate_cr_numbers",
    }
    if any(reason in fail_reasons for reason in reason_codes):
        status = "FAIL"
    elif reason_codes:
        status = "WARNING"
    else:
        status = "PASS"
    return ValidationReport(
        status=status,
        row_count=len(normalized),
        column_count=len(clean_columns),
        schema_version=schema_version,
        schema_changes=schema_changes,
        missingness=missingness,
        invalid_value_counts=invalid_value_counts,
        unknown_category_counts=unknown_category_counts,
        duplicate_row_count=duplicate_rows,
        repeated_identifier_counts=repeated_identifiers,
        identifier_columns=id_columns,
        unvalidated_target_columns=targets,
        potential_leakage_columns=potential_leakage,
        reason_codes=sorted(set(reason_codes)),
        row_classification=row_classification,
    )


def ingest_dataset(
    request: IngestionRequest,
    registry: DatasetRegistry,
    *,
    catalog: Mapping[str, Any] | None = None,
) -> tuple[str, ValidationReport]:
    """Validate a source in place, record metadata, and leave approval pending."""
    source_path = Path(request.source_path)
    source_hash: str | None = None
    validation: ValidationReport | None = None
    outcome = "rejected"
    reasons = _validate_request(request)
    if source_path.is_file():
        try:
            source_hash = sha256_file(source_path)
        except OSError:
            reasons.append("source_unreadable")
    try:
        catalog = catalog if catalog is not None else load_schema_catalog()
        validate_schema_catalog(catalog)
    except (TypeError, ValueError) as error:
        reasons.append(
            error.args[0] if error.args and isinstance(error.args[0], str)
            else "schema_catalog_invalid"
        )
        attempt_id = registry.record_attempt(
            dataset_id=_safe_text(request.dataset_id, 64),
            version=_safe_text(request.version, 64),
            category=_safe_text(request.category, 64),
            source=_safe_text(request.source, 200),
            schema_version=_safe_text(request.schema_version, 64),
            permission_status=_safe_text(request.permission_status, 32),
            source_hash=source_hash,
            validation_status="FAIL",
            outcome="rejected",
            reason_codes=reasons,
        )
        raise IngestionError(reasons[0], attempt_id) from error
    if (
        isinstance(request.category, str)
        and request.category not in catalog.get("schemas", {})
    ):
        reasons.append("unknown_category")
    if isinstance(request.category, str) and isinstance(request.schema_version, str):
        try:
            schema = get_dataset_schema(
                request.category, request.schema_version, catalog
            )
        except ValueError:
            schema = None
            reasons.append("unknown_schema_version")
    else:
        schema = None
        reasons.append("unknown_schema_version")

    if reasons:
        attempt_id = registry.record_attempt(
            dataset_id=_safe_text(request.dataset_id, 64),
            version=_safe_text(request.version, 64),
            category=_safe_text(request.category, 64),
            source=_safe_text(request.source, 200),
            schema_version=_safe_text(request.schema_version, 64),
            permission_status=_safe_text(request.permission_status, 32),
            source_hash=source_hash,
            validation_status="FAIL",
            outcome="rejected",
            reason_codes=reasons,
        )
        raise IngestionError(reasons[0], attempt_id)

    try:
        frame, sheet_name = _read_dataset(source_path, request.sheet_name)
        validation = validate_frame(
            frame,
            schema,
            schema_version=request.schema_version,
            expected_rows=request.expected_rows,
            category=request.category,
        )
        if request.access_scope == "public" and validation.identifier_columns:
            validation = replace(
                validation,
                status="FAIL",
                reason_codes=sorted(
                    set(validation.reason_codes)
                    | {"public_input_contains_identifier_columns"}
                ),
            )
        if sha256_file(source_path) != source_hash:
            raise IngestionError("source_changed_during_validation")
        outcome = "accepted_pending_approval" if validation.status != "FAIL" else "rejected"
        reasons = list(validation.reason_codes)
        try:
            registry.register_dataset(
                dataset_id=request.dataset_id,
                version=request.version,
                category=request.category,
                source=request.source,
                source_path=str(source_path.resolve()),
                acquired_date=request.acquired_date,
                permission_status=request.permission_status,
                access_scope=request.access_scope,
                permission_reference=request.permission_reference,
                schema_version=request.schema_version,
                sheet_name=sheet_name,
                expected_rows=request.expected_rows,
                source_hash=source_hash,
                validation_status=validation.status,
                approval_status="pending",
                validation_report=validation.to_dict(),
            )
        except sqlite3.IntegrityError as error:
            if (
                "UNIQUE constraint failed: dataset_registry.dataset_id, "
                "dataset_registry.version"
            ) not in str(error):
                raise
            reasons.append("dataset_version_already_registered")
            outcome = "rejected"
    except IngestionError as error:
        reasons.append(error.reason_code)
        outcome = "rejected"
        if validation is None:
            validation = ValidationReport(
                status="FAIL",
                row_count=0,
                column_count=0,
                schema_version=request.schema_version,
                schema_changes={
                    "missing_columns": [],
                    "unexpected_columns": [],
                    "duplicate_columns": [],
                },
                missingness={},
                invalid_value_counts={},
                unknown_category_counts={},
                duplicate_row_count=0,
                repeated_identifier_counts={},
                identifier_columns=[],
                unvalidated_target_columns=[],
                potential_leakage_columns=[],
                reason_codes=sorted(set(reasons)),
            )
    except (OSError, pd.errors.ParserError, pd.errors.EmptyDataError, ValueError) as error:
        reasons.append(f"read_or_validation_error:{type(error).__name__}")
        outcome = "rejected"
        validation = ValidationReport(
            status="FAIL",
            row_count=0,
            column_count=0,
            schema_version=request.schema_version,
            schema_changes={
                "missing_columns": [],
                "unexpected_columns": [],
                "duplicate_columns": [],
            },
            missingness={},
            invalid_value_counts={},
            unknown_category_counts={},
            duplicate_row_count=0,
            repeated_identifier_counts={},
            identifier_columns=[],
            unvalidated_target_columns=[],
            potential_leakage_columns=[],
            reason_codes=sorted(set(reasons)),
        )

    attempt_id = registry.record_attempt(
        dataset_id=_safe_text(request.dataset_id, 64),
        version=_safe_text(request.version, 64),
        category=_safe_text(request.category, 64),
        source=_safe_text(request.source, 200),
        schema_version=_safe_text(request.schema_version, 64),
        permission_status=_safe_text(request.permission_status, 32),
        source_hash=source_hash,
        validation_status=validation.status,
        outcome=outcome,
        reason_codes=sorted(set(reasons)),
    )
    if outcome == "rejected":
        primary_reason = (
            "public_input_contains_identifier_columns"
            if "public_input_contains_identifier_columns" in reasons
            else sorted(set(reasons))[0] if reasons else "ingestion_rejected"
        )
        raise IngestionError(
            primary_reason, attempt_id
        )
    return attempt_id, validation
