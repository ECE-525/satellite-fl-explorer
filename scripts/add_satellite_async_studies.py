"""Safely add two asynchronous satellite studies to the existing study selector.

Run this from the local GitHub project with:
    python3 scripts/add_satellite_async_studies.py

Creates one local backup before changing app.py. Re-running is safe.
"""
from __future__ import annotations

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
APP = ROOT / "app.py"
MODULE = ROOT / "interface" / "satellite_async_studies.py"
DATA = ROOT / "experiments" / "results" / "async_pilot"
BACKUP = ROOT / "app.py.before_async_studies.bak"


def main() -> int:
    if not APP.is_file():
        print(f"ERROR: Can't find website entrypoint at {APP}")
        return 1
    if not MODULE.is_file():
        print(f"ERROR: Missing {MODULE}")
        return 1
    for folder in ("01_contact_frequency", "02_staleness_policy"):
        if not (DATA / folder / "summary.csv").is_file():
            print(f"ERROR: Missing data in {DATA / folder}. Copy the full add-on into the GitHub project first.")
            return 1
    source = APP.read_text(encoding="utf-8")
    if "ASYNC_STUDY_DEFS" in source and "render_async_study(selected_key)" in source:
        print("Already integrated. No changes to app.py were necessary.")
        return 0

    def_marker = "def render_measured_studies() -> None:"
    selection_marker = "    definition = STUDY_DEFS[selected_key]"
    if def_marker not in source or selection_marker not in source:
        print("ERROR: This app.py does not use the expected measured-study selector.")
        print("The files were not changed. Share your app.py so the integration can be adapted to this version.")
        return 1
    if "ASYNC_STUDY_DEFS" in source or "render_async_study(selected_key)" in source:
        print("ERROR: app.py looks partially modified already. No files were changed.")
        return 1
    if source.count(def_marker) != 1 or source.count(selection_marker) != 1:
        print("ERROR: Found multiple study selectors. No files were changed.")
        return 1

    integration_import = (
        "from interface.satellite_async_studies import ASYNC_STUDY_DEFS, render_async_study\n"
        "STUDY_DEFS.update(ASYNC_STUDY_DEFS)\n\n\n"
    )
    patched = source.replace(def_marker, integration_import + def_marker, 1)
    patched = patched.replace(
        selection_marker,
        "    if selected_key in ASYNC_STUDY_DEFS:\n"
        "        render_async_study(selected_key)\n"
        "        return\n"
        + selection_marker,
        1,
    )
    # Update the five-50-round intro to reflect the two new asynchronous studies.
    original_intro = (
        "Compare actual saved FedAvg runs over 50 communication rounds. These plots are loaded "
        "from Member A's JSON/CSV results; changing the selections filters measured curves and does not retrain a model."
    )
    new_intro = (
        "Compare five 50-round FedAvg studies and two asynchronous satellite-communication studies. "
        "All graphs use saved EuroSAT measurements. Selecting curves does not retrain a model."
    )
    patched = patched.replace(original_intro, new_intro)

    try:
        compile(patched, str(APP), "exec")
    except SyntaxError as exc:
        print("ERROR: Generated code did not compile. The original file was not changed:", exc)
        return 1

    if not BACKUP.exists():
        BACKUP.write_text(source, encoding="utf-8")
    APP.write_text(patched, encoding="utf-8")
    ignore = ROOT / ".gitignore"
    lines = ignore.read_text(encoding="utf-8") if ignore.exists() else ""
    for entry in (".venv/", ".DS_Store", "__pycache__/", ".streamlit/secrets.toml", "app.py.before_async_studies.bak"):
        if entry not in lines.splitlines():
            lines += ("\n" if lines and not lines.endswith("\n") else "") + entry + "\n"
    ignore.write_text(lines, encoding="utf-8")
    print("SUCCESS: Added two new studies to the existing 'Choose a parameter study' selector.")
    print("  6. Satellite contact frequency")
    print("  7. Stale update handling")
    print("Original app.py backed up locally to", BACKUP.name)
    print("Your original five studies and other website pages were preserved.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
