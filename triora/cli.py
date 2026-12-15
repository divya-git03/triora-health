"""Command-line interface for controlled local dataset ingestion."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Sequence

from triora.analysis import AnalysisGateError, run_approved_analysis
from triora.ingestion import (
    ACCESS_SCOPES,
    PERMISSION_STATUSES,
    IngestionError,
    IngestionRequest,
    ingest_dataset,
)
from triora.registry import DatasetRegistry


DEFAULT_REGISTRY = Path(".triora/dataset_registry.sqlite3")
CATEGORIES = ("pcos", "thyroid", "endometriosis", "adenomyosis")


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="triora",
        description="Validate and analyze permitted datasets in a controlled local environment.",
    )
    parser.add_argument(
        "--registry",
        type=Path,
        default=DEFAULT_REGISTRY,
        help=f"Local SQLite registry path (default: {DEFAULT_REGISTRY})",
    )
    commands = parser.add_subparsers(dest="command", required=True)

    ingest = commands.add_parser("ingest", help="Validate a dataset without modifying it.")
    ingest.add_argument("--dataset-id", required=True)
    ingest.add_argument("--category", choices=CATEGORIES, required=True)
    ingest.add_argument("--source-path", type=Path, required=True)
    ingest.add_argument("--source", required=True, help="Citation or source description.")
    ingest.add_argument("--version", required=True)
    ingest.add_argument("--acquired-date", required=True, help="ISO date YYYY-MM-DD.")
    ingest.add_argument(
        "--permission-status", choices=sorted(PERMISSION_STATUSES), required=True
    )
    ingest.add_argument("--access-scope", choices=sorted(ACCESS_SCOPES), required=True)
    ingest.add_argument("--permission-reference")
    ingest.add_argument("--schema-version", required=True)
    ingest.add_argument("--expected-rows", type=int)
    ingest.add_argument("--sheet-name")

    commands.add_parser("datasets", help="List registered dataset versions.")
    attempts = commands.add_parser("attempts", help="List recent ingestion attempts.")
    attempts.add_argument("--limit", type=int, default=100)

    approve = commands.add_parser("approve", help="Explicitly approve a validated version.")
    approve.add_argument("--dataset-id", required=True)
    approve.add_argument("--version", required=True)
    approve.add_argument("--approver", required=True)
    approve.add_argument("--reason", required=True)
    approve.add_argument("--acknowledge-warnings", action="store_true")

    run = commands.add_parser(
        "run", help="Run aggregate analysis for an explicitly approved dataset version."
    )
    run.add_argument("--dataset-id", required=True)
    run.add_argument("--version", required=True)
    run.add_argument(
        "--output-root",
        type=Path,
        default=Path("research_results/ingestion_runs"),
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = _parser().parse_args(argv)
    registry = DatasetRegistry(args.registry)
    try:
        if args.command == "ingest":
            request = IngestionRequest(
                dataset_id=args.dataset_id,
                category=args.category,
                source_path=args.source_path,
                source=args.source,
                version=args.version,
                acquired_date=args.acquired_date,
                permission_status=args.permission_status,
                access_scope=args.access_scope,
                schema_version=args.schema_version,
                permission_reference=args.permission_reference,
                expected_rows=args.expected_rows,
                sheet_name=args.sheet_name,
            )
            attempt_id, report = ingest_dataset(request, registry)
            print(
                json.dumps(
                    {
                        "attempt_id": attempt_id,
                        "status": report.status,
                        "row_count": report.row_count,
                        "reason_codes": report.reason_codes,
                        "approval_status": "pending",
                    },
                    sort_keys=True,
                )
            )
        elif args.command == "datasets":
            print(json.dumps(registry.list_datasets(), indent=2, sort_keys=True))
        elif args.command == "attempts":
            if args.limit < 1:
                raise ValueError("limit_must_be_positive")
            print(json.dumps(registry.list_attempts(args.limit), indent=2, sort_keys=True))
        elif args.command == "approve":
            registry.approve_dataset(
                dataset_id=args.dataset_id,
                version=args.version,
                approver=args.approver,
                reason=args.reason,
                acknowledge_warnings=args.acknowledge_warnings,
            )
            print("Dataset version approved for local analysis.")
        elif args.command == "run":
            output_path = run_approved_analysis(
                registry,
                dataset_id=args.dataset_id,
                version=args.version,
                output_root=args.output_root,
            )
            print(f"Aggregate research outputs written to: {output_path}")
    except IngestionError as error:
        details = {"error": error.reason_code}
        if error.attempt_id:
            details["attempt_id"] = error.attempt_id
        print(json.dumps(details, sort_keys=True), file=sys.stderr)
        return 2
    except (AnalysisGateError, ValueError) as error:
        print(json.dumps({"error": str(error)}, sort_keys=True), file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
