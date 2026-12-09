"""Validate the saved Member A measured-results bundle (stdlib only)."""
from __future__ import annotations
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "experiments" / "results" / "pilot"
STUDY_FOLDERS = {
    "alpha": "01_data_distribution",
    "clients": "02_number_of_satellites",
    "epochs": "03_local_epochs",
    "participation": "04_client_participation",
    "samples": "05_training_data_size",
}


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open("r", newline="", encoding="utf-8-sig") as fh:
        return list(csv.DictReader(fh))


def main() -> None:
    index = read_csv(ROOT / "index.csv")
    assert index, "index.csv contains no cases"
    case_count = 0
    for study, folder in STUDY_FOLDERS.items():
        entries = [row for row in index if row["study"] == study]
        assert entries, f"No index entries for {study}"
        curves = read_csv(ROOT / folder / "round_curves.csv")
        curve_cases = {row["case"] for row in curves}
        index_cases = {row["case"] for row in entries}
        assert curve_cases == index_cases, f"Cases mismatch for {study}: curves={curve_cases}, index={index_cases}"
        for case in index_cases:
            case_rows = [row for row in curves if row["case"] == case]
            rounds = sorted(int(row["round"]) for row in case_rows)
            assert rounds == list(range(51)), f"{study}/{case} rounds are not 0..50"
        for entry in entries:
            path = ROOT / entry["json_path"]
            assert path.is_file(), f"Missing JSON: {path}"
            result = json.loads(path.read_text(encoding="utf-8"))
            assert result.get("round_metric_split") == "validation", f"Unexpected metric split in {path}"
            assert result.get("final_test_metrics") is None, f"Pilot test metrics unexpectedly present in {path}"
            rounds = result.get("round_metrics", [])
            assert [int(r["round"]) for r in rounds] == list(range(51)), f"JSON rounds not 0..50: {path}"
            sizes = result.get("client_sample_counts", [])
            class_counts = result.get("client_class_counts", [])
            assert len(sizes) == len(class_counts), f"Client count mismatch in {path}"
            for client_id, (n, counts) in enumerate(zip(sizes, class_counts)):
                assert sum(counts) == n, f"Client {client_id} class counts do not sum to samples in {path}"
            assert sum(sizes) == result.get("train_size"), f"Client samples do not sum to train_size in {path}"
            case_count += 1
    print(f"Validated {case_count} measured runs across {len(STUDY_FOLDERS)} studies; each includes rounds 0–50.")
    print("All indexed JSON files exist; class/sample totals and curve case labels agree.")
    print("All pilot results are correctly labeled validation-only; final_test_metrics is null.")


if __name__ == "__main__":
    main()
