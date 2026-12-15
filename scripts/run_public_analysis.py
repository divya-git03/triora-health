"""Run explicitly approved aggregate analysis for a deidentified public input."""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path

from triora.analysis import AnalysisGateError, run_approved_analysis
from triora.ingestion import IngestionError, ingest_dataset
from triora.registry import DatasetRegistry
from scripts.validate_public_dataset import _read_metadata


CATEGORIES = {"pcos", "thyroid", "endometriosis", "adenomyosis"}
SAFE_COMPONENT = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,63}$")


def run_public_analysis(
    *,
    category: str,
    dataset_id: str,
    version: str,
    approver: str,
    reason: str,
    acknowledge_warnings: bool,
    approval_identity_verified: bool = False,
    dataset_root: Path = Path("datasets/public-permitted"),
    output_root: Path = Path("research_results/ingestion_runs"),
    registry_path: Path = Path(".triora/dataset_registry.sqlite3"),
) -> Path:
    if not approval_identity_verified:
        raise ValueError("verified_identity_and_environment_required")
    if category not in CATEGORIES:
        raise ValueError("unknown_category")
    if not SAFE_COMPONENT.fullmatch(dataset_id):
        raise ValueError("invalid_dataset_id")
    if not SAFE_COMPONENT.fullmatch(version):
        raise ValueError("invalid_dataset_version")
    if not approver.strip() or not reason.strip():
        raise ValueError("approver_and_reason_required")
    registry = DatasetRegistry(registry_path)
    metadata_path = (
        dataset_root / category / dataset_id / version / "metadata.json"
    )
    if not metadata_path.is_file():
        attempt_id = registry.record_attempt(
            dataset_id=dataset_id,
            version=version,
            category=category,
            source="public_manual_analysis",
            schema_version="unknown",
            permission_status="unknown",
            source_hash=None,
            validation_status="FAIL",
            outcome="rejected",
            reason_codes=["public_dataset_metadata_not_found"],
        )
        raise IngestionError("public_dataset_metadata_not_found", attempt_id)
    try:
        request, _ = _read_metadata(
            metadata_path, category, dataset_root / category
        )
        if request.dataset_id != dataset_id or request.version != version:
            raise ValueError("public_dataset_metadata_identity_mismatch")
    except ValueError as error:
        reason = error.args[0] if error.args else "public_metadata_invalid"
        attempt_id = registry.record_attempt(
            dataset_id=dataset_id,
            version=version,
            category=category,
            source="public_manual_analysis",
            schema_version="unknown",
            permission_status="unknown",
            source_hash=None,
            validation_status="FAIL",
            outcome="rejected",
            reason_codes=[str(reason)],
        )
        raise IngestionError(str(reason), attempt_id) from error
    ingest_dataset(request, registry)
    registry.approve_dataset(
        dataset_id=dataset_id,
        version=version,
        approver=approver,
        reason=reason,
        acknowledge_warnings=acknowledge_warnings,
    )
    return run_approved_analysis(
        registry,
        dataset_id=dataset_id,
        version=version,
        output_root=output_root,
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--category", required=True)
    parser.add_argument("--dataset-id", required=True)
    parser.add_argument("--version", required=True)
    parser.add_argument("--approver", required=True)
    parser.add_argument("--reason", required=True)
    parser.add_argument("--acknowledge-warnings", action="store_true")
    args = parser.parse_args()
    try:
        output_directory = run_public_analysis(
            category=args.category,
            dataset_id=args.dataset_id,
            version=args.version,
            approver=args.approver,
            reason=args.reason,
            acknowledge_warnings=args.acknowledge_warnings,
            approval_identity_verified=(
                os.environ.get("TRIORA_APPROVAL_VERIFIED") == "true"
            ),
        )
    except (AnalysisGateError, IngestionError, ValueError) as error:
        reason = error.reason_code if isinstance(error, IngestionError) else str(error)
        details = {"error": reason}
        if isinstance(error, IngestionError) and error.attempt_id:
            details["attempt_id"] = error.attempt_id
        print(json.dumps(details, sort_keys=True), file=sys.stderr)
        return 2

    output_path = output_directory.as_posix()
    output_file = os.environ.get("GITHUB_OUTPUT")
    if output_file:
        with Path(output_file).open("a", encoding="utf-8") as file:
            file.write(f"artifact_path={output_path}\n")
    print(json.dumps({"output_directory": output_path}, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
