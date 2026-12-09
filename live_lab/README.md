# SatFL Live Lab V3

## Run on your Mac
Extract the ZIP. In Terminal:

```bash
cd ~/Downloads/satellite_fl_live_lab_v3
source ~/Downloads/satellite_fl_live_lab/.venv/bin/activate
python prepare_pack.py --root ~/Downloads/satellite_fl_live_lab/data
python -m streamlit run app.py
```

Adjust the old dataset path and environment path if they differ. For a fresh environment use `python3 -m venv .venv`, `source .venv/bin/activate`, `python -m pip install -r requirements.txt`. No new full dataset download is required. If you do not have EuroSAT, obtain the RGB archive from https://doi.org/10.5281/zenodo.7711810 and extract it. Pack creation selects 350 images/class (3,500 total). The pack contains actual resized EuroSAT images, not model weights; the program partitions up to 3,000 training images and up to 500 held-out evaluation images. The dataset itself is NOT included in the ZIP. Without a pack, enter the local original dataset folder in the app. The local folder must have at least 350 images per class for default settings.

## Comparison
Choose 1–3 experiments. Run together interleaves one step per unfinished simulation; Run one experiment updates only that experiment's saved result. Shared settings include model, seed, holdout, batch, augmentation and evaluation interval; changing them clears saved comparisons. Each scenario has independent satellite count, IID/Dirichlet partition, sample count, epochs, steps, participation, contacts, delay, aggregation and stale policy. All models start from identical random weights within a comparison. Training subsets are nested, and the holdout is shared; changing data size does not change holdout. Evaluation at step zero, every N steps and final; intermediate metrics are null rather than fabricated. Compare by step, accepted uploads, payload or image presentations. Results persist only in current browser session, until cleared or shared settings change. Download CSV/configs before closing. Compact CNN (12/24/48 filters, 2×2 adaptive pooling, 64 dense, 26,538 parameters) or Balanced (16/32/64, 4×4 pooling, 64 dense, 90,058 parameters) at fixed 32×32 resolution. Both use AdamW, GroupNorm and simple geometric augmentation. Default: 1,500 training, 500 evaluation, 1 local epoch, 20 steps, batch 32, evaluation every 2 steps. For a more accurate comparison increase images, epochs or steps, or select Balanced. V3.1 workload safety cap: 600,000 full-participation image presentations per launch; a non-blocking warning appears above 300,000. The workload display counts only experiments selected for the current launch. Unique training images remain capped at 3,000 per experiment. One training job at a time per server process, to protect shared CPU; separate visitors have separate session results. No background jobs. A 30–60-second target is not guaranteed; measure on deployed server. Actual satellite contacts are simulated probabilities, not orbital dynamics. The repeatedly evaluated holdout is for educational validation, not an untouched final test set.

## Add to existing SatFL525Proj website
Copy the entire `satellite_fl_live_lab_v3` folder into the repository root (including `__init__.py`, app.py, engine.py, `data/eurosat_mini.npz`, attribution and dataset license; exclude `.venv` and caches). Merge the dependencies from this folder's requirements.txt into the existing repository-root requirements.txt; do not replace the rest of the project's dependencies. Resolve any existing torch pin and use the Linux CPU wheel; V3 does not need torchvision. Community Cloud Python 3.12 is suitable. In existing `app.py`, in `render_explore()`, add `"Live EuroSAT lab"` to the options of `explore_mode = st.radio(...)` (or your current equivalent). Immediately after the radio, before existing mode-specific branches, insert:

```python
if explore_mode == "Live EuroSAT lab":
    from satellite_fl_live_lab_v3.app import render_lab
    render_lab()
    return
```

Do not add a second set_page_config call. Leave measured studies and synthetic prototype intact. The nested module handles its own dataset path relative to its file, so no local absolute path is required. If your deployment uses `interface/app.py` rather than root app.py, adapt the actual entrypoint and ensure the repository root is importable (or place the V3 folder beside that entrypoint). Check your Streamlit app's settings for the exact branch and entrypoint. Commit to a test branch first, verify locally and in a staging deployment, then merge into deployed branch to retain existing URL. No existing repo files were changed by this package. Keep the original dataset's license and attribution when publishing the generated pack. No user needs to install Python; computation runs on the shared cloud server. Cloud resource limits vary.

## Tests
`python -m unittest test_engine -v`. Backend tests use generated artificial images only; they do not establish actual EuroSAT accuracy. Streamlit UI syntax checked; full browser and cloud deployment not verified. Timing microbenchmarks use random 32×32 tensors, not EuroSAT. Actual accuracy/runtime must be measured on real data. 
