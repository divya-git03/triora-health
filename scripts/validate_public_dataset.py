"""Validate allowlisted public inputs in CI without approving or analyzing them."""

from __future__ import annotations

import argparse
import json
import sys
import tempfile
from pathlib import Path
from typing import Any

from triora.ingestion import IngestionError, IngestionRequest, ingest_dataset
from triora.registry import DatasetRegistry


REQUIRED_METADATA = {
    "dataset_id",
    "source",
    "version",
    "acquired_date",
    "permission_status",
    "permission_reference",
    "schema_version",
    "source_file",
}


def _read_metadata(
    metadata_path: Path,
    category: str,
    allowed_root: Path,
) -> tuple[IngestionRequest, Path]:
    try:
        metadata: dict[str, Any] = json.loads(
            metadata_path.read_text(encoding="utf-8")
        )
    except (OSError, json.JSONDecodeError) as error:
        raise ValueError("metadata_unreadable") from error
    if not isinstance(metadata, dict):
        raise ValueError("metadata_must_be_an_object")
    missing = REQUIRED_METADATA - set(metadata)
    if missing:
        raise ValueError("metadata_fields_missing")
    string_fields = {
        "dataset_id",
        "source",
        "version",
        "acquired_date",
        "permission_status",
        "permission_reference",
        "schema_version",
        "source_file",
    }
    if any(not isinstance(metadata[field], str) for field in string_fields):
        raise ValueError("metadata_string_fields_invalid")
    if metadata["permission_status"] != "verified":
        raise ValueError("public_permission_must_be_verified")
    source_name = metadata["source_file"]
    if (
        not isinstance(source_name, str)
        or Path(source_name).name != source_name
        or source_name in {".", ".."}
    ):
        raise ValueError("source_file_must_be_a_local_filename")
    source_path = metadata_path.parent / source_name
    resolved_metadata = metadata_path.resolve()
    resolved_directory = metadata_path.parent.resolve()
    resolved_root = allowed_root.resolve()
    if (
        resolved_metadata.parent != resolved_directory
        or not resolved_metadata.is_relative_to(resolved_root)
        or not source_path.is_file()
        or source_path.resolve().parent != resolved_directory
        or not source_path.resolve().is_relative_to(resolved_root)
    ):
        raise ValueError("source_file_missing_or_outside_dataset_directory")
    request = IngestionRequest(
        dataset_id=metadata["dataset_id"],
        category=category,
        source_path=source_path,
        source=metadata["source"],
        version=metadata["version"],
        acquired_date=metadata["acquired_date"],
        permission_status=metadata["permission_status"],
        access_scope="public",
        permission_reference=metadata["permission_reference"],
        schema_version=metadata["schema_version"],
        expected_rows=metadata.get("expected_rows"),
        sheet_name=metadata.get("sheet_name"),
    )
    return request, source_path


def validate_directory(category: str, dataset_root: Path) -> int:
    if category not in {"pcos", "thyroid", "endometriosis", "adenomyosis"}:
        print("error=unknown_category", file=sys.stderr)
        return 2
    if not dataset_root.is_dir():
        return 0
    metadata_files = sorted(dataset_root.rglob("metadata.json"))

    failed = False
    with tempfile.TemporaryDirectory(prefix="triora-public-validation-") as temp_dir:
        registry = DatasetRegistry(Path(temp_dir) / "registry.sqlite3")
        if not metadata_files:
            attempt_id = registry.record_attempt(
                dataset_id="unknown",
                version="unknown",
                category=category,
                source="public_ci_validation",
                schema_version="unknown",
                permission_status="unknown",
                source_hash=None,
                validation_status="FAIL",
                outcome="rejected",
                reason_codes=["metadata_json_required"],
            )
            print(
                json.dumps(
                    {
                        "attempt_id": attempt_id,
                        "error": "metadata_json_required",
                    },
                    sort_keys=True,
                ),
                file=sys.stderr,
            )
            return 2
        for metadata_path in metadata_files:
            try:
                request, _ = _read_metadata(metadata_path, category, dataset_root)
                if (
                    request.dataset_id != metadata_path.parent.parent.name
                    or request.version != metadata_path.parent.name
                ):
                    raise ValueError("metadata_identity_mismatch")
                attempt_id, report = ingest_dataset(request, registry)
                print(
                    json.dumps(
                        {
                            "attempt_id": attempt_id,
                            "dataset_id": request.dataset_id,
                            "version": request.version,
                            "status": report.status,
                            "row_count": report.row_count,
                            "reason_codes": report.reason_codes,
                            "approval_status": "pending",
                        },
                        sort_keys=True,
                    )
                )
            except (IngestionError, ValueError) as error:
                failed = True
                reason = (
                    error.reason_code
                    if isinstance(error, IngestionError)
                    else str(error)
                )
                attempt_id = getattr(error, "attempt_id", None)
                if attempt_id is None:
                    attempt_id = registry.record_attempt(
                        dataset_id="invalid-metadata",
                        version="unknown",
                        category=category,
                        source="public_ci_validation",
                        schema_version="unknown",
                        permission_status="unknown",
                        source_hash=None,
                        validation_status="FAIL",
                        outcome="rejected",
                        reason_codes=[reason],
                    )
                print(
                    json.dumps(
                        {
                            "error": reason,
                            "attempt_id": attempt_id,
                        },
                        sort_keys=True,
                    ),
                    file=sys.stderr,
                )
    return 2 if failed else 0


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--category", required=True)
    parser.add_argument("--dataset-root", required=True, type=Path)
    args = parser.parse_args()
    return validate_directory(args.category, args.dataset_root)


if __name__ == "__main__":
    raise SystemExit(main())
