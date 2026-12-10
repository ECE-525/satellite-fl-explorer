# Merge the Live Lab into GitHub safely

Use the actual repository associated with the deployed Streamlit URL. Root app.py is the integrated entry point; the nested satellite_fl_streamlit directory was not changed. Check the deployed app's settings before pushing.

1. Download the companion `satellite-fl-live-merge.patch` into Downloads.
2. Open Terminal in a fresh clone of the GitHub repository. Run:

```bash
git status
git switch main
git pull --ff-only origin main
git switch -c live-eurosat-lab
git apply --check ~/Downloads/satellite-fl-live-merge.patch
git apply ~/Downloads/satellite-fl-live-merge.patch
```

If the check fails, stop: newer edits or a different repository layout may conflict. Do not force or replace the whole repository; merge the conflicting files. If the repository uses a default branch other than main, substitute its name.

3. Copy the real dataset pack and license (adjust path to match your local working V3):

```bash
cp ~/Downloads/satellite_fl_live_lab_v3/data/eurosat_mini.npz live_lab/data/
```

4. Activate the existing venv, install requirements, run validators and start the root app:

```bash
source ~/Downloads/satellite_fl_live_lab/.venv/bin/activate
python -m pip install -r requirements.txt
python scripts/validate_measured_results.py
python scripts/validate_async_studies.py
python -m unittest discover -s live_lab -p 'test_engine.py' -q
python -m streamlit run app.py
```

5. Verify Learn (all 8 modules), the 7 measured studies, AI tutor, Knowledge Check, and live training. Stop Streamlit with Ctrl+C. Include original EuroSAT license/copyright notices in live_lab/data before committing. Then inspect and commit:

```bash
git status --short
git add app.py requirements.txt interface/learn.py interface/measured_studies.py interface/satellite_async_studies.py live_lab experiments/results/async_pilot scripts README.md README_LIVE_LAB.md README_ADD_TWO_STUDIES.md MERGE_INSTRUCTIONS.md .gitignore
git diff --cached --stat
git commit -m "Integrate live EuroSAT lab and satellite communication studies"
git push -u origin live-eurosat-lab
```

6. Open GitHub, create a pull request into the deployed branch, review with teammates, and merge when ready. If Streamlit points to root app.py on that branch, it should update the existing URL. Retain the deployed Groq secrets. Do not commit API keys or a virtual environment. Test a small live run on the cloud before a larger comparison.
