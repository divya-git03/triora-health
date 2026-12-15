"""Transparent, fail-closed row classification for mixed-source workbooks."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Iterable

import pandas as pd


@dataclass(frozen=True)
class AdenomyosisClassification:
    patient_like: int
    glossary: int
    blank: int
    ambiguous: int
    eligible: int
    duplicate_serials: int
    duplicate_cr_numbers: int
    patient_indices: tuple[int, ...]
    glossary_indices: tuple[int, ...]
    blank_indices: tuple[int, ...]
    ambiguous_indices: tuple[int, ...]

    def to_dict(self) -> dict:
        return asdict(self)


def _clean_column_names(frame: pd.DataFrame) -> pd.DataFrame:
    clean = frame.copy()
    clean.columns = [str(column).strip() for column in clean.columns]
    return clean


def classify_adenomyosis_rows(
    frame: pd.DataFrame,
    *,
    serial_column: str = "serial no.",
    cr_column: str = "cr no.",
    age_column: str = "age",
) -> tuple[pd.DataFrame, AdenomyosisClassification]:
    """Classify rows without exposing row values; patient-like is not verified."""
    clean = _clean_column_names(frame)
    required = {serial_column, cr_column, age_column}
    missing = sorted(required - set(clean.columns))
    if missing:
        return clean.iloc[0:0].copy(), AdenomyosisClassification(
            patient_like=0,
            glossary=0,
            blank=len(clean),
            ambiguous=len(clean),
            eligible=0,
            duplicate_serials=0,
            duplicate_cr_numbers=0,
            patient_indices=(),
            glossary_indices=(),
            blank_indices=tuple(clean.index.astype(int).tolist()),
            ambiguous_indices=tuple(clean.index.astype(int).tolist()),
        )

    patient_indices: list[int] = []
    glossary_indices: list[int] = []
    blank_indices: list[int] = []
    ambiguous_indices: list[int] = []

    serials = pd.to_numeric(clean[serial_column], errors="coerce")
    cr_numbers = pd.to_numeric(clean[cr_column], errors="coerce")
    ages = pd.to_numeric(clean[age_column], errors="coerce")

    for position, (index, row) in enumerate(clean.iterrows()):
        nonblank = row.notna() & row.astype("string").str.strip().ne("")
        nonblank_count = int(nonblank.sum())
        if nonblank_count == 0:
            blank_indices.append(position)
            continue

        serial = serials.iloc[position]
        cr_number = cr_numbers.iloc[position]
        age = ages.iloc[position]

        if (
            pd.notna(serial)
            and pd.notna(cr_number)
            and pd.notna(age)
            and float(serial).is_integer()
            and float(serial) >= 1
            and float(age) >= 0
            and nonblank_count >= 20
        ):
            patient_indices.append(position)
            continue

        if (
            pd.isna(serial)
            and pd.isna(cr_number)
            and pd.isna(age)
            and nonblank_count == 1
            and "hypothyroidism" in clean.columns
        ):
            glossary_indices.append(position)
            continue

        ambiguous_indices.append(position)

    patient_frame = clean.iloc[patient_indices].copy()
    serial_values = pd.to_numeric(
        patient_frame[serial_column], errors="coerce"
    )
    cr_values = pd.to_numeric(patient_frame[cr_column], errors="coerce")
    duplicate_serial_mask = serial_values.notna() & serial_values.duplicated(
        keep=False
    )
    duplicate_cr_mask = cr_values.notna() & cr_values.duplicated(keep=False)
    duplicate_serials = int(duplicate_serial_mask.sum())
    duplicate_cr_numbers = int(duplicate_cr_mask.sum())
    duplicate_serial_values = set(serial_values[duplicate_serial_mask].tolist())
    duplicate_cr_values = set(cr_values[duplicate_cr_mask].tolist())

    eligible_indices: list[int] = []
    for patient_offset, position in enumerate(patient_indices):
        serial = serial_values.iloc[patient_offset]
        cr_number = cr_values.iloc[patient_offset]
        if (
            pd.notna(serial)
            and pd.notna(cr_number)
            and serial not in duplicate_serial_values
            and cr_number not in duplicate_cr_values
        ):
            eligible_indices.append(position)

    eligible_frame = clean.iloc[eligible_indices].copy()

    return eligible_frame, AdenomyosisClassification(
        patient_like=len(patient_indices),
        glossary=len(glossary_indices),
        blank=len(blank_indices),
        ambiguous=len(ambiguous_indices),
        eligible=len(eligible_indices),
        duplicate_serials=duplicate_serials,
        duplicate_cr_numbers=duplicate_cr_numbers,
        patient_indices=tuple(patient_indices),
        glossary_indices=tuple(glossary_indices),
        blank_indices=tuple(blank_indices),
        ambiguous_indices=tuple(ambiguous_indices),
    )
