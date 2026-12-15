"""Strict deterministic parsing for the thyroid0387 source layout."""

from __future__ import annotations

import re
from pathlib import Path

import pandas as pd

THYROID_COLUMNS = [
    "age", "sex", "on_thyroxine", "query_on_thyroxine",
    "on_antithyroid_medication", "sick", "pregnant", "thyroid_surgery",
    "I131_treatment", "query_hypothyroid", "query_hyperthyroid", "lithium",
    "goitre", "tumor", "hypopituitary", "psych", "TSH_measured", "TSH",
    "T3_measured", "T3", "TT4_measured", "TT4", "T4U_measured", "T4U",
    "FTI_measured", "FTI", "TBG_measured", "TBG", "referral_source",
]
NUMERIC_COLUMNS = ["age", "TSH", "T3", "TT4", "T4U", "FTI", "TBG"]
DIAGNOSIS_PATTERN = re.compile(r"^(?:-|[A-T]+(?:\|[A-T]+)?)$")


class ThyroidParseError(ValueError):
    """Raised for malformed thyroid source records or impossible ages."""


def parse_thyroid0387(
    source_path: Path | str,
) -> tuple[pd.DataFrame, dict[str, int]]:
    path = Path(source_path)
    records: list[list[str]] = []
    diagnosis_counts: dict[str, int] = {}
    malformed_count = 0
    missing_record_id_count = 0

    with path.open("r", encoding="utf-8") as source:
        for line_number, line in enumerate(source, start=1):
            line = line.strip()
            if not line:
                continue
            match = re.search(r"\[(\d+)\]$", line)
            if not match:
                missing_record_id_count += 1
                malformed_count += 1
                continue
            record_id = match.group(1)
            line_without_id = re.sub(r"\[\d+\]$", "", line).strip()
            values = [value.strip() for value in line_without_id.split(",")]
            if len(values) != 30:
                malformed_count += 1
                continue
            diagnosis = values[29]
            if not DIAGNOSIS_PATTERN.fullmatch(diagnosis):
                malformed_count += 1
                continue
            records.append(values[:29] + [diagnosis, record_id])
            diagnosis_counts[diagnosis] = diagnosis_counts.get(diagnosis, 0) + 1

    if malformed_count:
        raise ThyroidParseError(
            f"strict_thyroid_parse_failed: malformed_records={malformed_count}"
        )
    if not records:
        raise ThyroidParseError("strict_thyroid_parse_failed: no_records")

    frame = pd.DataFrame(
        records,
        columns=THYROID_COLUMNS + ["Diagnosis", "Record_ID"],
    )
    frame = frame.replace("?", pd.NA)
    for column in NUMERIC_COLUMNS:
        frame[column] = pd.to_numeric(frame[column], errors="coerce")

    anomalous_age_count = int(
        (
            frame["age"].notna()
            & ((frame["age"] < 0) | (frame["age"] > 120))
        ).sum()
    )

    frame["Comment_Status"] = frame["Diagnosis"].map(
        lambda value: "No_comment" if value == "-" else "Has_comment"
    )
    report = {
        "parsed_records": len(frame),
        "malformed_records": malformed_count,
        "missing_record_id_records": missing_record_id_count,
        "anomalous_age_records": anomalous_age_count,
    }
    return frame, report


def generate_thyroid_corrected(
    source_path: Path | str,
    output_path: Path | str,
    *,
    overwrite: bool = False,
) -> tuple[pd.DataFrame, dict[str, int]]:
    frame, report = parse_thyroid0387(source_path)
    output = Path(output_path)
    if output.exists() and not overwrite:
        raise FileExistsError(
            "historical_output_exists_use_new_versioned_path"
        )
    output.parent.mkdir(parents=True, exist_ok=True)
    frame.to_csv(output, index=False)
    return frame, report
