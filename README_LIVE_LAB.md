# Live EuroSAT Lab merge into latest GitHub snapshot

Root `app.py` is the entry point. The newer eight Learn modules, quiz bank, Groq/Ollama tutor, visual theme and five saved study files were preserved. Two additional saved satellite studies and V3.1 live lab were restored from the locally tested integration. The nested `satellite_fl_streamlit/` legacy copy is unchanged; do not deploy its entry point for this version.

## Local setup on Mac

```bash
cd ~/Downloads/satellite-fl-explorer-live
source ~/Downloads/satellite_fl_live_lab/.venv/bin/activate
python -m pip install -r requirements.txt
cp ~/Downloads/satellite_fl_live_lab_v3/data/eurosat_mini.npz live_lab/data/
python -m streamlit run app.py
```

If the pack is in the prior integrated website, copy from that project's `live_lab/data/` instead. Alternatively generate it: `python live_lab/prepare_pack.py --root ~/Downloads/satellite_fl_live_lab/data --out live_lab/data/eurosat_mini.npz`. The pack is not included here. Include original dataset license/notice when redistributing.

## GitHub / Streamlit

Merge into a fresh clone of the actual deployed repository, on a new branch. See `MERGE_INSTRUCTIONS.md`. Confirm the connected branch and **root app.py** entry point in Streamlit. Python 3.11 or 3.12 recommended for CPU wheel. Preserve existing Streamlit secrets; do not commit keys. A single server training job can run at once per process. Cap 600,000 image presentations; warning at 300,000. Real EuroSAT and cloud runtime still require local/deployed tests.
