# Add two satellite communication studies to the current Satellite FL Explorer

This **add-on** is meant to be copied into your existing local GitHub repository. **Do not replace your entire website.** It contains only one new UI module, the two newer results folders, and two scripts.

## What it adds

6. **Satellite contact frequency:** equal / slightly uneven / strongly uneven schedules (3 measured runs).
7. **Stale update handling:** constant mixing / inverse-staleness / exponential decay / reject stale updates > 3 (4 measured runs).

The model trains and is validated on EuroSAT data, while satellite contact visibility is **simulated**. These are asynchronous event-driven results recorded over **400 simulated hours** (~250 server updates), not the 50 synchronous communication rounds of the first five studies.

## Mac installation (in VS Code terminal)

1. Extract `satellite_fl_async_studies_addon.zip` in your Downloads folder.
2. Run the following commands from any terminal:

   ```bash
   cd /Users/miguelayala/Documents/GitHub/satellite-fl-pilot-test
   ditto ~/Downloads/satellite_fl_async_studies_addon .
   python3 scripts/add_satellite_async_studies.py
   python3 scripts/validate_async_studies.py
   ```

   If the extracted folder is elsewhere, replace the path after `ditto` with the actual folder you extracted (type `ditto `, drag the folder from Finder into Terminal, then type a space and `.`).

3. Restart the website:

   ```bash
   ./.venv/bin/python -m streamlit run app.py
   ```

4. Open `http://localhost:8501` and go to **Explore & Results → Measured parameter studies**. In **Choose a parameter study**, you should now see items **6** and **7**.

The installer edits only `app.py` and adds an ignore rule to `.gitignore`; it saves a local backup as `app.py.before_async_studies.bak`. It intentionally does **not** overwrite the original five-study `experiments/results/pilot/index.csv`, any existing `.streamlit` settings, or `.git`.

## What to inspect

- Select curves and choose whether the x-axis is **server updates** or **simulated elapsed hours**.
- Select a server update to inspect its recorded validation metrics.
- Compare the per-satellite scheduled contact rates and the contact timeline.
- For staleness policies, compare recorded staleness and applied update-mixing weights.
- Use the tables to compare final validation accuracy, loss, accepted updates, and rejected uploads.

The website does not retrain these experiments. All results are loaded from the CSV/JSON files supplied with the add-on.

## If the automatic installer says it cannot find the study selector

Do not manually overwrite `app.py`. The current website's study code may be organized differently. Share your current `app.py` so the code can be integrated into that version exactly.

## Deploy to GitHub after testing

Commit the new `interface/satellite_async_studies.py`, `experiments/results/async_pilot/`, `scripts/` additions, `.gitignore`, and updated `app.py` in GitHub Desktop, then push to your testing repository. Never commit `.venv/`, private secrets, or local backups.
