"""TRIORA controlled research-data validation tools."""

from triora.analysis import AnalysisGateError, run_approved_analysis
from triora.ingestion import (
    IngestionError,
    IngestionRequest,
    ValidationReport,
    ingest_dataset,
    load_schema_catalog,
    validate_frame,
)
from triora.registry import DatasetRegistry
from triora.row_classification import (
    AdenomyosisClassification,
    classify_adenomyosis_rows,
)
from triora.thyroid import (
    ThyroidParseError,
    generate_thyroid_corrected,
    parse_thyroid0387,
)
from triora.version_stability import (
    VersionComparison,
    compare_dataset_versions,
)

__version__ = "0.1.0"

__all__ = [
    "AnalysisGateError",
    "DatasetRegistry",
    "IngestionError",
    "IngestionRequest",
    "ValidationReport",
    "AdenomyosisClassification",
    "__version__",
    "ingest_dataset",
    "load_schema_catalog",
    "run_approved_analysis",
    "validate_frame",
    "classify_adenomyosis_rows",
    "ThyroidParseError",
    "parse_thyroid0387",
    "generate_thyroid_corrected",
    "VersionComparison",
    "compare_dataset_versions",
]
