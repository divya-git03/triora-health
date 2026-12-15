"""Local SQLite registry for dataset provenance, approvals, and run history."""

from __future__ import annotations

import json
import sqlite3
import uuid
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterator


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


class DatasetRegistry:
    """Persist metadata only; patient-level rows never enter the registry."""

    def __init__(self, path: Path | str) -> None:
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self._initialize()

    @contextmanager
    def _connect(self) -> Iterator[sqlite3.Connection]:
        connection = sqlite3.connect(self.path)
        connection.row_factory = sqlite3.Row
        connection.execute("PRAGMA foreign_keys = ON")
        try:
            yield connection
            connection.commit()
        except BaseException:
            connection.rollback()
            raise
        finally:
            connection.close()

    def _initialize(self) -> None:
        with self._connect() as connection:
            connection.executescript(
                """
                PRAGMA foreign_keys = ON;
                CREATE TABLE IF NOT EXISTS dataset_registry (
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
                    sheet_name TEXT,
                    expected_rows INTEGER,
                    source_hash TEXT,
                    validation_status TEXT NOT NULL,
                    approval_status TEXT NOT NULL,
                    validation_report_json TEXT NOT NULL,
                    approved_by TEXT,
                    approval_reason TEXT,
                    warnings_acknowledged INTEGER NOT NULL DEFAULT 0,
                    acknowledged_warning_codes_json TEXT NOT NULL DEFAULT '[]',
                    created_at TEXT NOT NULL,
                    approved_at TEXT,
                    PRIMARY KEY (dataset_id, version)
                );
                CREATE TABLE IF NOT EXISTS ingestion_attempts (
                    attempt_id TEXT PRIMARY KEY,
                    dataset_id TEXT NOT NULL,
                    version TEXT NOT NULL,
                    category TEXT NOT NULL,
                    source TEXT NOT NULL,
                    schema_version TEXT NOT NULL,
                    permission_status TEXT NOT NULL,
                    source_hash TEXT,
                    validation_status TEXT NOT NULL,
                    outcome TEXT NOT NULL,
                    reason_codes_json TEXT NOT NULL,
                    attempted_at TEXT NOT NULL
                );
                CREATE TABLE IF NOT EXISTS analysis_runs (
                    run_id TEXT PRIMARY KEY,
                    dataset_id TEXT NOT NULL,
                    version TEXT NOT NULL,
                    source_hash TEXT NOT NULL,
                    pipeline TEXT NOT NULL,
                    output_path TEXT,
                    status TEXT NOT NULL,
                    reason_code TEXT,
                    created_at TEXT NOT NULL,
                    FOREIGN KEY (dataset_id, version)
                        REFERENCES dataset_registry(dataset_id, version)
                );
                """
            )
            columns = {
                row["name"]
                for row in connection.execute(
                    "PRAGMA table_info(dataset_registry)"
                )
            }
            if "sheet_name" not in columns:
                connection.execute(
                    "ALTER TABLE dataset_registry ADD COLUMN sheet_name TEXT"
                )
            if "warnings_acknowledged" not in columns:
                connection.execute(
                    "ALTER TABLE dataset_registry ADD COLUMN "
                    "warnings_acknowledged INTEGER NOT NULL DEFAULT 0"
                )
            if "acknowledged_warning_codes_json" not in columns:
                connection.execute(
                    "ALTER TABLE dataset_registry ADD COLUMN "
                    "acknowledged_warning_codes_json TEXT NOT NULL DEFAULT '[]'"
                )

    def record_attempt(
        self,
        *,
        dataset_id: str,
        version: str,
        category: str,
        source: str,
        schema_version: str,
        permission_status: str,
        source_hash: str | None,
        validation_status: str,
        outcome: str,
        reason_codes: list[str],
    ) -> str:
        attempt_id = str(uuid.uuid4())
        with self._connect() as connection:
            connection.execute(
                """
                INSERT INTO ingestion_attempts (
                    attempt_id, dataset_id, version, category, source,
                    schema_version, permission_status, source_hash,
                    validation_status, outcome, reason_codes_json, attempted_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    attempt_id,
                    dataset_id,
                    version,
                    category,
                    source,
                    schema_version,
                    permission_status,
                    source_hash,
                    validation_status,
                    outcome,
                    json.dumps(sorted(set(reason_codes))),
                    utc_now(),
                ),
            )
        return attempt_id

    def register_dataset(
        self,
        *,
        dataset_id: str,
        version: str,
        category: str,
        source: str,
        source_path: str,
        acquired_date: str,
        permission_status: str,
        access_scope: str,
        permission_reference: str | None,
        schema_version: str,
        sheet_name: str | None,
        expected_rows: int | None,
        source_hash: str | None,
        validation_status: str,
        approval_status: str,
        validation_report: dict[str, Any],
    ) -> None:
        with self._connect() as connection:
            connection.execute(
                """
                INSERT INTO dataset_registry (
                    dataset_id, version, category, source, source_path,
                    acquired_date, permission_status, access_scope,
                    permission_reference, schema_version, sheet_name, expected_rows,
                    source_hash, validation_status, approval_status,
                    validation_report_json, created_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    dataset_id,
                    version,
                    category,
                    source,
                    source_path,
                    acquired_date,
                    permission_status,
                    access_scope,
                    permission_reference,
                    schema_version,
                    sheet_name,
                    expected_rows,
                    source_hash,
                    validation_status,
                    approval_status,
                    json.dumps(validation_report, sort_keys=True),
                    utc_now(),
                ),
            )

    def get_dataset(self, dataset_id: str, version: str) -> dict[str, Any] | None:
        with self._connect() as connection:
            row = connection.execute(
                "SELECT * FROM dataset_registry WHERE dataset_id = ? AND version = ?",
                (dataset_id, version),
            ).fetchone()
        if row is None:
            return None
        result = dict(row)
        result["validation_report"] = json.loads(result.pop("validation_report_json"))
        result["warnings_acknowledged"] = bool(
            result["warnings_acknowledged"]
        )
        result["acknowledged_warning_codes"] = json.loads(
            result.pop("acknowledged_warning_codes_json")
        )
        return result

    def list_datasets(self) -> list[dict[str, Any]]:
        with self._connect() as connection:
            rows = connection.execute(
                """
                SELECT dataset_id, version, category, source, acquired_date,
                       permission_status, access_scope, schema_version, source_hash,
                       validation_status, approval_status, warnings_acknowledged,
                       acknowledged_warning_codes_json, created_at, approved_at
                FROM dataset_registry ORDER BY category, dataset_id, version
                """
            ).fetchall()
        datasets = []
        for row in rows:
            item = dict(row)
            item["warnings_acknowledged"] = bool(
                item["warnings_acknowledged"]
            )
            item["acknowledged_warning_codes"] = json.loads(
                item.pop("acknowledged_warning_codes_json")
            )
            datasets.append(item)
        return datasets

    def list_attempts(self, limit: int = 100) -> list[dict[str, Any]]:
        with self._connect() as connection:
            rows = connection.execute(
                """
                SELECT attempt_id, dataset_id, version, category, source,
                       schema_version, permission_status, source_hash,
                       validation_status, outcome, reason_codes_json, attempted_at
                FROM ingestion_attempts ORDER BY attempted_at DESC LIMIT ?
                """,
                (limit,),
            ).fetchall()
        attempts = []
        for row in rows:
            item = dict(row)
            item["reason_codes"] = json.loads(item.pop("reason_codes_json"))
            attempts.append(item)
        return attempts

    def approve_dataset(
        self,
        *,
        dataset_id: str,
        version: str,
        approver: str,
        reason: str,
        acknowledge_warnings: bool,
    ) -> None:
        with self._connect() as connection:
            row = connection.execute(
                """
                SELECT permission_status, access_scope, validation_status,
                       approval_status, validation_report_json
                FROM dataset_registry WHERE dataset_id = ? AND version = ?
                """,
                (dataset_id, version),
            ).fetchone()
            if row is None:
                raise ValueError("Dataset version is not registered.")
            if row["approval_status"] == "approved":
                raise ValueError("Dataset version is already approved.")
            if row["permission_status"] != "verified":
                raise ValueError("Permission status must be verified before analysis approval.")
            if row["access_scope"] not in {"public", "controlled"}:
                raise ValueError("A valid public or controlled access scope is required.")
            if row["validation_status"] == "FAIL":
                raise ValueError("A failed dataset cannot be approved.")
            if row["validation_status"] == "WARNING" and not acknowledge_warnings:
                raise ValueError("Warnings must be acknowledged explicitly.")
            if not approver.strip() or not reason.strip():
                raise ValueError("Approver and approval reason are required.")
            warning_codes = (
                json.loads(row["validation_report_json"]).get("reason_codes", [])
                if row["validation_status"] == "WARNING"
                else []
            )
            connection.execute(
                """
                UPDATE dataset_registry
                SET approval_status = 'approved', approved_by = ?,
                    approval_reason = ?, approved_at = ?,
                    warnings_acknowledged = ?,
                    acknowledged_warning_codes_json = ?
                WHERE dataset_id = ? AND version = ?
                """,
                (
                    approver.strip(),
                    reason.strip(),
                    utc_now(),
                    int(row["validation_status"] == "WARNING"),
                    json.dumps(sorted(set(warning_codes))),
                    dataset_id,
                    version,
                ),
            )

    def record_run(
        self,
        *,
        run_id: str,
        dataset_id: str,
        version: str,
        source_hash: str,
        pipeline: str,
        output_path: str | None,
        status: str,
        reason_code: str | None = None,
    ) -> None:
        with self._connect() as connection:
            connection.execute(
                """
                INSERT INTO analysis_runs (
                    run_id, dataset_id, version, source_hash, pipeline,
                    output_path, status, reason_code, created_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    run_id,
                    dataset_id,
                    version,
                    source_hash,
                    pipeline,
                    output_path,
                    status,
                    reason_code,
                    utc_now(),
                ),
            )
