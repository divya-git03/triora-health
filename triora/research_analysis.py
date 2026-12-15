"""Disease-specific, exploratory adapters for original TRIORA analyses."""

from __future__ import annotations

from typing import Any, Iterable, Mapping

import numpy as np
import pandas as pd
from scipy import stats
from statsmodels.stats.multitest import multipletests

from triora.row_classification import classify_adenomyosis_rows


BOOTSTRAP_ITERATIONS = 2000
BOOTSTRAP_SEED = 20261213


def _numeric_stats(frame: pd.DataFrame, column: str) -> dict:
    numeric = pd.to_numeric(frame[column], errors="coerce").dropna()
    if len(numeric):
        q1, q3 = numeric.quantile([0.25, 0.75])
        return {
            "n": len(numeric),
            "missing_count": int(frame[column].isna().sum()),
            "missing_percentage": round(
                100 * frame[column].isna().mean(), 3
            ),
            "mean": float(numeric.mean()),
            "standard_deviation": float(numeric.std(ddof=1))
            if len(numeric) > 1 else np.nan,
            "median": float(numeric.median()),
            "iqr": float(q3 - q1),
            "minimum": float(numeric.min()),
            "maximum": float(numeric.max()),
        }
    return {
        "n": 0,
        "missing_count": int(frame[column].isna().sum()),
        "missing_percentage": round(
            100 * frame[column].isna().mean(), 3
        ),
        "mean": np.nan,
        "standard_deviation": np.nan,
        "median": np.nan,
        "iqr": np.nan,
        "minimum": np.nan,
        "maximum": np.nan,
    }


def _base_row(
    category: str,
    dataset_id: str,
    version: str,
    variable: str,
) -> dict:
    return {
        "dataset_id": dataset_id,
        "version": version,
        "category": category,
        "variable": variable,
        "analysis_type": "descriptive_continuous",
        "n": np.nan,
        "missing_count": np.nan,
        "missing_percentage": np.nan,
        "mean": np.nan,
        "standard_deviation": np.nan,
        "median": np.nan,
        "iqr": np.nan,
        "minimum": np.nan,
        "maximum": np.nan,
        "category_value": "",
        "category_count": np.nan,
        "category_percentage": np.nan,
        "category_denominator": np.nan,
        "category_denominator_type": "",
        "p_value": np.nan,
        "adjusted_p_value": np.nan,
        "effect_size": np.nan,
        "effect_size_direction": "",
        "ci_95_low": np.nan,
        "ci_95_high": np.nan,
        "method": "aggregate_descriptive",
        "exploratory": True,
    }


def _descriptive_rows(
    frame: pd.DataFrame,
    category: str,
    dataset_id: str,
    version: str,
    columns: Iterable[str],
) -> list[dict]:
    rows: list[dict] = []
    for column in columns:
        if column not in frame.columns:
            continue
        row = _base_row(category, dataset_id, version, column)
        row.update(_numeric_stats(frame, column))
        rows.append(row)
    return rows


def _categorical_frequency_rows(
    frame: pd.DataFrame,
    category: str,
    dataset_id: str,
    version: str,
    columns: Iterable[str],
) -> list[dict]:
    rows: list[dict] = []
    for column in columns:
        if column not in frame.columns:
            continue
        series = frame[column]
        missing_count = int(series.isna().sum())
        counts = (
            series.dropna()
            .astype("string")
            .value_counts()
            .sort_index(key=lambda index: index.astype(str).str.casefold())
        )
        for category_value, count in counts.items():
            row = _base_row(category, dataset_id, version, column)
            row.update({
                "analysis_type": "categorical_frequency",
                "n": int(series.count()),
                "missing_count": missing_count,
                "missing_percentage": round(
                    100 * missing_count / len(frame), 3
                ) if len(frame) else 0.0,
                "category_value": str(category_value),
                "category_count": int(count),
                "category_percentage": round(
                    100 * int(count) / len(frame), 3
                ) if len(frame) else 0.0,
                "category_denominator": len(frame),
                "category_denominator_type": "all_rows",
                "method": "frequency; MISSING retained explicitly",
            })
            rows.append(row)
        if missing_count or counts.empty:
            row = _base_row(category, dataset_id, version, column)
            row.update({
                "analysis_type": "categorical_frequency",
                "n": int(series.count()),
                "missing_count": missing_count,
                "missing_percentage": round(
                    100 * missing_count / len(frame), 3
                ) if len(frame) else 0.0,
                "category_value": "MISSING",
                "category_count": missing_count,
                "category_percentage": round(
                    100 * missing_count / len(frame), 3
                ) if len(frame) else 0.0,
                "category_denominator": len(frame),
                "category_denominator_type": "all_rows",
                "method": "frequency; MISSING retained explicitly",
            })
            rows.append(row)
    return rows


def _pcos_analysis(
    frame: pd.DataFrame,
    dataset_id: str,
    version: str,
) -> pd.DataFrame:
    rows: list[dict] = []
    numeric_columns = [
        "Age (yrs)", "Weight (Kg)", "Height(Cm)", "BMI",
        "Pulse rate(bpm)", "RR (breaths/min)", "Hb(g/dl)",
        "Cycle length(days)", "Marraige Status (Yrs)",
        "FSH(mIU/mL)", "LH(mIU/mL)", "FSH/LH",
        "Hip(inch)", "Waist(inch)", "Waist:Hip Ratio",
        "TSH (mIU/L)", "AMH(ng/mL)", "PRL(ng/mL)",
        "Vit D3 (ng/mL)", "PRG(ng/mL)", "RBS(mg/dl)",
        "BP _Systolic (mmHg)", "BP _Diastolic (mmHg)",
        "Follicle No. (L)", "Follicle No. (R)",
        "Avg. F size (L) (mm)", "Avg. F size (R) (mm)",
        "Endometrium (mm)", "I   beta-HCG(mIU/mL)",
        "II    beta-HCG(mIU/mL)", "AMH(ng/mL).1",
    ]
    rows.extend(
        _descriptive_rows(frame, "pcos", dataset_id, version, numeric_columns)
    )
    categorical_columns = [
        "Blood Group", "Cycle(R/I)", "Pregnant(Y/N)",
        "Weight gain(Y/N)", "hair growth(Y/N)",
        "Skin darkening (Y/N)", "Hair loss(Y/N)", "Pimples(Y/N)",
        "Fast food (Y/N)", "Reg.Exercise(Y/N)",
    ]
    rows.extend(
        _categorical_frequency_rows(
            frame,
            "pcos",
            dataset_id,
            version,
            categorical_columns,
        )
    )

    for column in numeric_columns:
        if column not in frame.columns:
            continue
        numeric = pd.to_numeric(frame[column], errors="coerce").dropna()
        if len(numeric) < 4:
            continue
        q1, q3 = numeric.quantile([0.25, 0.75])
        iqr = q3 - q1
        lower = q1 - 1.5 * iqr
        upper = q3 + 1.5 * iqr
        count = int(((numeric < lower) | (numeric > upper)).sum())
        row = _base_row("pcos", dataset_id, version, column)
        row.update({
            "analysis_type": "iqr_exploratory_flag",
            "n": len(numeric),
            "category_count": count,
            "category_percentage": round(100 * count / len(numeric), 3),
            "category_value": "outside_1_5_IQR",
            "method": "1.5-IQR screen; original observations retained",
        })
        rows.append(row)

    if "AMH(ng/mL)" in frame.columns and "AMH(ng/mL).1" in frame.columns:
        amh1 = pd.to_numeric(frame["AMH(ng/mL)"], errors="coerce")
        amh2 = pd.to_numeric(frame["AMH(ng/mL).1"], errors="coerce")
        paired = pd.DataFrame({"amh1": amh1, "amh2": amh2}).dropna()
        difference = paired["amh2"] - paired["amh1"]
        row = _base_row(
            "pcos",
            dataset_id,
            version,
            "AMH(ng/mL).1 - AMH(ng/mL)",
        )
        row.update({
            "dataset_id": dataset_id,
            "analysis_type": "amh_paired_difference_exploratory",
            "n": len(difference),
            "median": float(difference.median()) if len(difference) else np.nan,
            "minimum": float(difference.min()) if len(difference) else np.nan,
            "maximum": float(difference.max()) if len(difference) else np.nan,
            "method": "column2 minus column1; paired provenance unresolved",
        })
        rows.append(row)

    if {"FSH(mIU/mL)", "LH(mIU/mL)", "FSH/LH"}.issubset(frame.columns):
        fsh = pd.to_numeric(frame["FSH(mIU/mL)"], errors="coerce")
        lh = pd.to_numeric(frame["LH(mIU/mL)"], errors="coerce")
        reported = pd.to_numeric(frame["FSH/LH"], errors="coerce")
        calculated = fsh / lh.where(lh != 0)
        difference = (reported - calculated).abs()
        difference = difference.dropna()
        row = _base_row("pcos", dataset_id, version, "reported_FSH_LH_minus_calculated")
        row.update({
            "analysis_type": "fsh_lh_ratio_consistency_exploratory",
            "n": len(difference),
            "median": float(difference.median()) if len(difference) else np.nan,
            "minimum": float(difference.min()) if len(difference) else np.nan,
            "maximum": float(difference.max()) if len(difference) else np.nan,
            "method": "absolute difference between reported and FSH/LH",
        })
        rows.append(row)

    target = "PCOS (Y/N)"
    comparisons = [
        "BMI", "Hb(g/dl)", "FSH(mIU/mL)", "LH(mIU/mL)",
        "TSH (mIU/L)", "PRL(ng/mL)", "Follicle No. (L)",
        "Follicle No. (R)", "Endometrium (mm)", "RBS(mg/dl)",
        "Pulse rate(bpm)", "RR (breaths/min)",
    ]
    if target in frame.columns:
        p_values: list[float] = []
        comparison_rows: list[dict] = []
        source_target = pd.to_numeric(frame[target], errors="coerce")
        for column in comparisons:
            if column not in frame.columns:
                continue
            numeric = pd.to_numeric(frame[column], errors="coerce")
            source_group_0 = numeric[source_target == 0].dropna()
            source_group_1 = numeric[source_target == 1].dropna()
            if len(source_group_0) < 2 or len(source_group_1) < 2:
                continue
            result = stats.mannwhitneyu(
                source_group_0, source_group_1, alternative="two-sided"
            )
            u_group_0 = float(result.statistic)
            n_group_0 = len(source_group_0)
            n_group_1 = len(source_group_1)
            u_group_1 = n_group_0 * n_group_1 - u_group_0
            effect = (2 * u_group_1 / (n_group_0 * n_group_1)) - 1
            median_difference = float(
                source_group_1.median() - source_group_0.median()
            )
            row = _base_row("pcos", dataset_id, version, column)
            row.update({
                "analysis_type": "exploratory_target_group_comparison",
                "n": n_group_0 + n_group_1,
                "median": median_difference,
                "p_value": float(result.pvalue),
                "effect_size": effect,
                "effect_size_direction": "group 1 minus group 0",
                "method": (
                    "Mann-Whitney U two-sided; source label 1 minus source "
                    "label 0; unvalidated target semantics and classification "
                    "criteria unverified, exploratory only"
                ),
                "exploratory": True,
            })
            p_values.append(float(result.pvalue))
            comparison_rows.append(row)
        if p_values:
            adjusted = multipletests(p_values, method="fdr_bh")[1]
            for row, adjusted_p in zip(comparison_rows, adjusted):
                row["adjusted_p_value"] = float(adjusted_p)
        rows.extend(comparison_rows)

    return pd.DataFrame(rows)


def _thyroid_analysis(
    frame: pd.DataFrame,
    dataset_id: str,
    version: str,
    schema: Mapping[str, Any],
) -> pd.DataFrame:
    columns = ["age", "TSH", "T3", "TT4", "T4U", "FTI", "TBG"]
    rows = _descriptive_rows(frame, "thyroid", dataset_id, version, columns)
    allowed_values = schema.get("allowed_values", {})
    for column in schema["roles"].get("categorical", []):
        if column not in frame.columns:
            continue
        series = frame[column]
        allowed = allowed_values.get(column)
        if allowed is None:
            allowed = list(series.dropna().unique())
        normalized_allowed = {
            str(value).strip().casefold(): str(value) for value in allowed
        }
        normalized_series = series.map(
            lambda value: "" if pd.isna(value) else str(value).strip().casefold()
        )
        missing_count = int(series.isna().sum())
        unknown_mask = series.notna() & ~normalized_series.isin(
            normalized_allowed
        )
        category_counts = {
            str(value): int((normalized_series == str(value).strip().casefold()).sum())
            for value in allowed
        }
        category_counts["MISSING"] = missing_count
        category_counts["UNKNOWN"] = int(unknown_mask.sum())
        denominator = len(frame)
        for category_value, count in category_counts.items():
            row = _base_row("thyroid", dataset_id, version, column)
            row.update({
                "analysis_type": "categorical_frequency",
                "n": denominator,
                "missing_count": missing_count,
                "missing_percentage": round(
                    100 * missing_count / denominator, 3
                ) if denominator else 0.0,
                "category_value": category_value,
                "category_count": count,
                "category_percentage": round(
                    100 * count / denominator, 3
                ) if denominator else 0.0,
                "category_denominator": denominator,
                "category_denominator_type": "all_rows",
                "method": (
                    "schema categories plus MISSING and UNKNOWN; raw values "
                    "preserved; UNKNOWN excluded from category-specific "
                    "calculations"
                ),
            })
            rows.append(row)
    if "age" in frame.columns:
        age = pd.to_numeric(frame["age"], errors="coerce")
        count = int(((age < 0) | (age > 120)).sum())
        row = _base_row("thyroid", dataset_id, version, "age")
        row.update({
            "analysis_type": "age_range_review",
            "n": int(age.notna().sum()),
            "category_count": count,
            "category_percentage": round(
                100 * count / len(frame), 3
            ) if len(frame) else 0.0,
            "category_value": "outside_0_120",
            "method": "strict age range screen; original observations preserved",
        })
        rows.append(row)
    return pd.DataFrame(rows)


def _bootstrap_median_difference(
    group0: np.ndarray,
    group1: np.ndarray,
    iterations: int = BOOTSTRAP_ITERATIONS,
) -> tuple[float, float]:
    rng = np.random.default_rng(BOOTSTRAP_SEED)
    estimates = np.empty(iterations)
    for index in range(iterations):
        estimates[index] = (
            np.median(rng.choice(group1, len(group1), replace=True))
            - np.median(rng.choice(group0, len(group0), replace=True))
        )
    return tuple(np.percentile(estimates, [2.5, 97.5]))


def _endometriosis_analysis(
    frame: pd.DataFrame,
    dataset_id: str,
    version: str,
) -> pd.DataFrame:
    rows: list[dict] = []
    target = "Endometriosis_Stage"
    continuous = [
        "Age", "BMI", "Cycle_Length", "Age_of_Menarche",
        "Dysmenorrhea_Score", "Pelvic_Pain_Score",
        "Dyspareunia_Score", "Dyschezia_Score",
        "Urinary_Symptoms_Score", "CA_125_Level", "CRP_Level",
        "Mental_Health_Score",
    ]
    leakage = {
        "Dysmenorrhea_Score", "Pelvic_Pain_Score", "Dyspareunia_Score",
        "Dyschezia_Score", "Urinary_Symptoms_Score", "CA_125_Level",
        "CRP_Level", "Mental_Health_Score",
    }
    allowed = [column for column in continuous if column not in leakage]
    rows.extend(
        _descriptive_rows(frame, "endometriosis", dataset_id, version, allowed)
    )

    if target not in frame.columns:
        return pd.DataFrame(rows)
    stage = pd.to_numeric(frame[target], errors="coerce")
    comparison_columns = [column for column in continuous if column not in leakage]
    comparison_columns = [
        column for column in comparison_columns
        if column in frame.columns
    ]

    p_values: list[float] = []
    comparison_rows: list[dict] = []
    for column in comparison_columns:
        numeric = pd.to_numeric(frame[column], errors="coerce")
        group0 = numeric[stage == 0].dropna().to_numpy()
        group1 = numeric[stage == 1].dropna().to_numpy()
        if len(group0) < 2 or len(group1) < 2:
            continue
        result = stats.mannwhitneyu(group1, group0, alternative="two-sided")
        u1 = float(result.statistic)
        effect = (2 * u1 / (len(group1) * len(group0))) - 1
        ci_low, ci_high = _bootstrap_median_difference(group0, group1)
        median_difference = float(np.median(group1) - np.median(group0))
        row = _base_row("endometriosis", dataset_id, version, column)
        row.update({
            "analysis_type": "exploratory_stage_comparison",
            "n": len(group0) + len(group1),
            "median": median_difference,
            "p_value": float(result.pvalue),
            "effect_size": effect,
            "effect_size_direction": "stage 1 minus stage 0",
            "ci_95_low": float(ci_low),
            "ci_95_high": float(ci_high),
            "method": "Mann-Whitney U two-sided; rank-biserial for stage 1 minus stage 0; bootstrap percentile median-difference CI",
            "exploratory": True,
        })
        p_values.append(float(result.pvalue))
        comparison_rows.append(row)
    if p_values:
        adjusted = multipletests(p_values, method="fdr_bh")[1]
        for row, adjusted_p in zip(comparison_rows, adjusted):
            row["adjusted_p_value"] = float(adjusted_p)
    rows.extend(comparison_rows)
    return pd.DataFrame(rows)


def build_research_analysis(
    frame: pd.DataFrame,
    category: str,
    *,
    dataset_id: str,
    version: str,
    schema: Mapping[str, Any] | None = None,
) -> pd.DataFrame:
    frame = frame.copy()
    frame.columns = [str(column).strip() for column in frame.columns]
    if category == "pcos" and "Pulse rate(bpm)" in frame.columns:
        return _pcos_analysis(frame, dataset_id, version)
    if category == "thyroid" and "age" in frame.columns:
        if schema is None:
            from triora.ingestion import load_schema_catalog

            schema = load_schema_catalog()["schemas"]["thyroid"][
                "thyroid0387-corrected-v1"
            ]
        return _thyroid_analysis(frame, dataset_id, version, schema)
    if category == "endometriosis" and "Endometriosis_Stage" in frame.columns:
        return _endometriosis_analysis(frame, dataset_id, version)
    if category == "adenomyosis":
        eligible, classification = classify_adenomyosis_rows(frame)
        if classification.ambiguous:
            raise ValueError("adenomyosis_ambiguous_rows_rejected")
        if schema is None:
            from triora.ingestion import load_schema_catalog

            schema = load_schema_catalog()["schemas"]["adenomyosis"][
                "adenomyosis-source-v1"
            ]
        continuous = [
            column
            for column in schema["roles"].get("continuous", [])
            if column in eligible.columns
        ]
        categorical = [
            column
            for column in schema["roles"].get("categorical", [])
            if column in eligible.columns
        ]
        rows = _descriptive_rows(
            eligible,
            "adenomyosis",
            dataset_id,
            version,
            continuous,
        )
        rows.extend(
            _categorical_frequency_rows(
                eligible,
                "adenomyosis",
                dataset_id,
                version,
                categorical,
            )
        )
        return pd.DataFrame(rows)
    return pd.DataFrame()
