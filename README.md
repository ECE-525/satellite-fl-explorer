# Satellite FL Explorer

A Streamlit educational dashboard for federated learning in satellite networks.

## Main pages

- **Overview**: navigation cards, conceptual satellite dashboard, and local Ollama tutor.
- **Learn**: guided explanations of FedAvg, IID/non-IID data, and satellite constraints.
- **Explore & Results**: measured pilot studies and a Live EuroSAT Lab.
- **Knowledge Check**: scored multiple-choice questions with feedback.
- **Research**: literature directions and advanced satellite-FL concepts.

## Measured pilot studies

The repository includes Member A's offline FedAvg results under `experiments/results/pilot/`:

1. Data distribution: IID and Dirichlet alpha values 0.1, 0.2, 0.6, 1.0.
2. Number of clients: 2, 4, 8, 16.
3. Local epochs: 1, 2, 5.
4. Client participation: 12.5%, 25%, 50%, 75%, 100%.
5. Training images: 1,000, 2,000, 4,000, 6,000.

`index.csv` indexes the runs; each study folder contains `round_curves.csv`, per-run JSON files, summaries, and comparison plots. `manifest.json` records the configurations and split fingerprints. The Streamlit app loads the saved curves and run details; it does not retrain these measured experiments.

**Metric caveat:** the pilot round curves are validation accuracy and validation cross-entropy loss. `final_test_metrics` is null; the reserved test split was not evaluated in these pilot runs. Do not label validation curves as test accuracy. These are offline sequential simulations, not measurements from real satellites, orbital passes, or radio links.

## Live EuroSAT Lab

The live lab replaces the synthetic prototype with actual CNN training from scratch, with up to three configurable experiments. See [README_LIVE_LAB.md](README_LIVE_LAB.md) for local and cloud setup. Two additional saved satellite-communication studies are also included: contact frequency and stale update handling. Their curves are validation metrics, with simulated contacts and time.

## Run locally

Python 3.10+ recommended.

```powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe -m streamlit run app.py
```

Or activate the environment and run `streamlit run app.py`.

## AI tutor setup

The tutor supports two full-AI connection options plus a built-in educational fallback:

- **Streamlit Community Cloud (recommended):** add `GROQ_API_KEY = "your-key"` under the app's **Settings → Secrets**. The app uses Groq's hosted, OpenAI-compatible chat API and the model configured by `GROQ_MODEL` (default: `llama-3.3-70b-versatile`). Restart/reboot the app after adding secrets.
- **Local development:** install Ollama, then run `ollama pull llama3.2` and `ollama serve`. The default local endpoint is `http://localhost:11434`; override it with `OLLAMA_URL` and `OLLAMA_MODEL` if needed.
- If neither service is configured or reachable, the app uses a small built-in topic helper. It is not a generative AI model.

Example Streamlit secrets for hosted deployment:

```toml
GROQ_API_KEY = "your-groq-api-key"
# Optional:
# GROQ_MODEL = "llama-3.3-70b-versatile"
```

Never commit API keys or `.streamlit/secrets.toml` to GitHub. A cloud-hosted Streamlit app cannot connect to Ollama running on your personal laptop via `localhost`; use the hosted endpoint option for deployment.

## Repository layout

- `app.py`: main Streamlit application and page routing.
- `backend/`: legacy simulator helpers and measured-results data access helpers.
- `interface/`: Learn and measured-study visualization components.
- `content/`: quiz questions and explanations.
- `experiments/results/pilot/`: immutable offline measured experiment package.

## Reproducibility

The saved runs contain configuration metadata, random seed, validation/test split fingerprints, per-round validation metrics, client-level local training metrics, and actual participant IDs. The charts should be interpreted together with those recorded configurations; no general claim that one parameter value is always better is implied.
