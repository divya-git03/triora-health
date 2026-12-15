from __future__ import annotations

import json

import pytest

from scripts.run_synthetic_demo import CATEGORIES, DEMO_LABEL, run_synthetic_demo


def test_synthetic_demo_covers_all_categories_and_repeats_results(tmp_path) -> None:
    output = tmp_path / "synthetic-demo"
    manifest = run_synthetic_demo(output)

    assert [item["category"] for item in manifest["categories"]] == list(CATEGORIES)
    assert all(item["repeated_run_results_match"] for item in manifest["categories"])
    assert all(item["synthetic_label"] == DEMO_LABEL for item in manifest["categories"])
    assert manifest["clinical_evidence"] is False
    assert all(
        (output / f"SYNTHETIC_ONLY_{category}_statistical_results.csv").is_file()
        for category in CATEGORIES
    )
    assert (output / "SYNTHETIC_ONLY_README.md").is_file()
    written = json.loads(
        (output / "SYNTHETIC_ONLY_demo_provenance.json").read_text(
            encoding="utf-8"
        )
    )
    assert written["label"] == DEMO_LABEL


def test_synthetic_demo_does_not_overwrite_existing_output(tmp_path) -> None:
    output = tmp_path / "synthetic-demo"
    output.mkdir()
    marker = output / "keep.txt"
    marker.write_text("unchanged", encoding="utf-8")

    with pytest.raises(FileExistsError, match="synthetic_demo_output_directory_not_empty"):
        run_synthetic_demo(output)
    assert marker.read_text(encoding="utf-8") == "unchanged"
