"""Cross-version comparability and aggregate evidence stability reporting."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Iterable, Mapping

import numpy as np
import pandas as pd


@dataclass(frozen=True)
class VersionComparison:
    dataset_id: str
    from_version: str
    to_version: str
    variable: str
    comparable: bool
    reason: str
    n_from: int
    n_to: int
    missing_percentage_from: float
    missing_percentage_to: float
    median_from: float
    median_to: float
    mean_change: float
    median_change: float

    def to_dict(self) -> dict:
        return asdict(self)


def compare_dataset_versions(
    from_frame: pd.DataFrame,
    to_frame: pd.DataFrame,
    *,
    dataset_id: str,
    from_version: str,
    to_version: str,
    common_continuous: Iterable[str],
    schema_compatible: Mapping[str, str],
) -> list[VersionComparison]:
    """Compare only explicitly schema-compatible continuous variables."""
    rows: list[VersionComparison] = []
    for variable in common_continuous:
        if variable not in from_frame.columns or variable not in to_frame.columns:
            rows.append(VersionComparison(
                dataset_id=dataset_id,
                from_version=from_version,
                to_version=to_version,
                variable=variable,
                comparable=False,
                reason="variable_missing_in_one_version",
                n_from=int(from_frame.shape[0]),
                n_to=int(to_frame.shape[0]),
                missing_percentage_from=100.0,
                missing_percentage_to=100.0,
                median_from=np.nan,
                median_to=np.nan,
                mean_change=np.nan,
                median_change=np.nan,
            ))
            continue

        declared_type = schema_compatible.get(variable)
        if declared_type not in {"continuous", "count"}:
            rows.append(VersionComparison(
                dataset_id=dataset_id,
                from_version=from_version,
                to_version=to_version,
                variable=variable,
                comparable=False,
                reason="non_continuous_or_unsupported_variable",
                n_from=int(from_frame.shape[0]),
                n_to=int(to_frame.shape[0]),
                missing_percentage_from=100.0,
                missing_percentage_to=100.0,
                median_from=np.nan,
                median_to=np.nan,
                mean_change=np.nan,
                median_change=np.nan,
            ))
            continue

        before = pd.to_numeric(from_frame[variable], errors="coerce").dropna()
        after = pd.to_numeric(to_frame[variable], errors="coerce").dropna()
        missing_before = round(
            100 * from_frame[variable].isna().mean(), 3
        )
        missing_after = round(
            100 * to_frame[variable].isna().mean(), 3
        )
        median_before = float(before.median()) if len(before) else np.nan
        median_after = float(after.median()) if len(after) else np.nan
        mean_before = float(before.mean()) if len(before) else np.nan
        mean_after = float(after.mean()) if len(after) else np.nan

        comparable = len(before) >= 2 and len(after) >= 2
        reason = "comparability_requires_at_least_two_observed_values"
        if comparable:
            reason = "compatible_schema_and_continuous_values"

        rows.append(VersionComparison(
            dataset_id=dataset_id,
            from_version=from_version,
            to_version=to_version,
            variable=variable,
            comparable=comparable,
            reason=reason,
            n_from=len(before),
            n_to=len(after),
            missing_percentage_from=missing_before,
            missing_percentage_to=missing_after,
            median_from=median_before,
            median_to=median_after,
            mean_change=mean_after - mean_before
            if comparable else np.nan,
            median_change=median_after - median_before
            if comparable else np.nan,
        ))
    return rows
