from __future__ import annotations

import pytest

from triora.ingestion import get_dataset_schema, load_schema_catalog


@pytest.mark.parametrize(
    "category",
    ["pcos", "thyroid", "endometriosis", "adenomyosis"],
)
def test_category_schema_has_complete_nonoverlapping_roles(category: str) -> None:
    catalog = load_schema_catalog()
    schema_versions = catalog["schemas"][category]
    assert schema_versions
    for version in schema_versions:
        schema = get_dataset_schema(category, version, catalog)
        required = schema["required_columns"]
        assigned = [
            column
            for role, columns in schema["roles"].items()
            if role != "potential_leakage"
            for column in columns
        ]
        assert len(required) == len(set(required))
        assert len(assigned) == len(set(assigned))
        assert set(required) == set(assigned)
        assert set(schema["roles"]["potential_leakage"]).issubset(required)
