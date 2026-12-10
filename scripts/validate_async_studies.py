"""Validate the two newer event-driven satellite communication studies (stdlib only)."""
import csv
import json
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "experiments" / "results" / "async_pilot"
STUDIES = {"01_contact_frequency": 3, "02_staleness_policy": 4}


def rows(file):
    with file.open("r", newline="", encoding="utf-8-sig") as stream:
        return list(csv.DictReader(stream))


def main():
    for folder, count in STUDIES.items():
        root = DATA / folder
        summary = rows(root / "summary.csv")
        curves = rows(root / "update_curves.csv")
        profiles = rows(root / "contact_profiles.csv")
        assert len(summary) == count, f"Unexpected case count in {folder}"
        cases = {r["case"] for r in summary}
        assert {r["case"] for r in curves} == cases, f"Missing curves in {folder}"
        assert {r["case"] for r in profiles} == cases, f"Missing client profiles in {folder}"
        for record in summary:
            json_path = DATA / record["json_path"]
            assert json_path.exists(), f"Missing JSON file: {json_path}"
            obj = json.loads(json_path.read_text(encoding="utf-8"))
            assert obj["update_metric_split"] == "validation", json_path
            assert obj["final_test_metrics"] is None, json_path
            n = int(record["accepted_uploads"])
            curve_rows = [r for r in curves if r["case"] == record["case"]]
            actual = sorted(int(r["update"]) for r in curve_rows)
            assert actual == list(range(n+1)), (record["case"], len(actual), n)
            assert len(obj["update_metrics"]) == n + 1, record["case"]
            assert sum(obj["client_sample_counts"]) == obj["train_size"], record["case"]
            print(f"  OK {record['case']} — {n} accepted updates")
    print("Validated 7 measured runs in 2 satellite-communication studies.")
    print("All use validation curves, not held-out test results.")


if __name__ == "__main__":
    main()
