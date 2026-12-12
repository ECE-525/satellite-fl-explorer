
# SatFL Explorer

## Interactive Learning and Experimentation for Satellite Federated Learning

ECE 425/525 — Visual AI  
University of Arizona  
Fall 2026

## Team Members

- Miguel Ayala
- Dara Franklin
- Riley Erskine

## Project Links

- **Live Website:** [SatFL Explorer](https://satellite-fl-explorer-vrq4fshpvuarufej3smux5.streamlit.app/)
- **Demonstration Video:** [Final Project Demo](https://youtu.be/cYW6nuvj7Jk)
- **Source Code:** [GitHub Repository](https://github.com/Exh0d/satellite-fl-explorer)

## Project Overview

SatFL Explorer is an interactive educational web application designed to help students and engineers understand federated learning (FL) in satellite networks.

Federated learning enables distributed clients to collaboratively train a shared machine learning model without directly exchanging their local training data. Satellite networks introduce additional challenges, including heterogeneous data distributions, intermittent communication, uneven client participation, and stale model updates.

The platform combines interactive educational modules, recorded experimental results, real-time parameter exploration, live EuroSAT model training, knowledge checks, and an integrated AI tutor.

## Main Features

### Overview

- Centralized navigation and learning pathway.
- Illustrative satellite constellation and ground-station visualization.
- Experiment summary metrics.
- Integrated AI tutor.

### Learn

Eight interactive educational modules covering:

1. Federated learning fundamentals
2. Satellite applications
3. IID and non-IID data
4. Intermittent satellite contact
5. Staleness and scheduling
6. Resource heterogeneity
7. Inter-satellite links
8. Split federated learning

The learning modules include interactive visualizations, adjustable parameters, and activities organized around beginner, intermediate, and advanced learning objectives.

### Explore & Results — Measured Parameter Studies

Seven recorded experimental studies examine:

- IID and non-IID data distributions
- Number of satellite clients
- Number of local training epochs
- Client participation
- Training dataset size
- Satellite contact imbalance
- Stale-update handling policies

Users can compare experimental configurations, inspect communication rounds, and explore recorded validation accuracy, loss, data distributions, and communication behavior.

These results were generated through previously conducted EuroSAT experiments and are loaded from saved data rather than retrained when users change a control.

### Live EuroSAT Lab

The Live EuroSAT Lab performs on-demand federated learning using PyTorch CNN models and a subset of real EuroSAT satellite imagery.

Users can configure and compare up to three independent experiments by adjusting:

- Number of satellites
- Training dataset size
- Local epochs
- Communication steps
- IID or non-IID data distribution
- Dirichlet concentration parameter
- Client participation
- Contact probability and imbalance
- Synchronous or asynchronous aggregation
- Communication delays
- Staleness policies

Experimental results include validation accuracy, cross-entropy loss, accepted uploads, communication payload, class distributions, and confusion matrices.

### Knowledge Check

Interactive questions and explanatory feedback reinforce federated learning concepts and encourage users to interpret experimental results.

### AI Tutor

The integrated AI tutor provides additional explanations about federated learning, satellite communication constraints, and available experimental results.

The deployed tutor uses Groq's hosted AI inference API. A limited built-in educational helper is available as a fallback when the external AI service is unavailable.

### Research

The Research section provides additional literature and resources related to federated learning and satellite communication systems.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application and backend development |
| Streamlit | Interactive web interface |
| PyTorch | CNN training and federated learning experiments |
| Plotly | Interactive experimental visualizations |
| NumPy | Numerical processing |
| Pandas | Experimental data processing |
| EuroSAT | Satellite image classification dataset |
| Groq API | Hosted AI tutor inference |
| GitHub | Source-code management |
| Streamlit Community Cloud | Website deployment |

## Installation and Local Setup

### Prerequisites

- Python 3.12
- pip
- Git, if cloning the repository
- Internet access for hosted AI tutor functionality

### 1. Clone the Repository

```bash
git clone https://github.com/Exh0d/satellite-fl-explorer.git
cd satellite-fl-explorer
```

Alternatively, download the repository as a ZIP file and extract it.

### 2. Create a Virtual Environment

Windows (PowerShell):

```powershell
py -m venv .venv
```

macOS/Linux:

```bash
python3 -m venv .venv
```

### 3. Install Dependencies

Windows:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

macOS/Linux:

```bash
.venv/bin/python -m pip install -r requirements.txt
```

### 4. Configure the AI Tutor (Optional)

Create a Groq API key at:

https://console.groq.com/keys

Create a file named `.streamlit/secrets.toml` inside the project directory.

Add the following configuration:

```toml
GROQ_API_KEY = "YOUR_API_KEY"
GROQ_MODEL = "openai/gpt-oss-120b"
```

Replace `YOUR_API_KEY` with your own API key.

Do not commit API keys or the secrets.toml file to GitHub.

When deploying through Streamlit Community Cloud, enter these values in the application's Secrets settings instead.

### 5. Run the Application

Windows:

```powershell
.\.venv\Scripts\python.exe -m streamlit run app.py
```

macOS/Linux:

```bash
.venv/bin/python -m streamlit run app.py
```

Open the local URL displayed in the terminal, typically:

http://localhost:8501

## System Architecture

The application contains three main functional components:

1. **Educational Interface:** Interactive learning modules, knowledge checks, research resources, and AI tutor assistance.

2. **Recorded Experimental Studies:** Previously generated PyTorch EuroSAT experimental results stored in CSV/JSON files and displayed through interactive Plotly visualizations.

3. **Live EuroSAT Lab:** On-demand server-side CNN training with configurable federated learning and simulated satellite communication conditions.

Recorded experiments and live training are separate computation paths. Selecting recorded results does not initiate new model training.

## Performance

Local interface response-time testing was conducted on a Lenovo Yoga Pro 9 laptop equipped with an Intel Core Ultra 7 processor and NVIDIA GeForce RTX 4050 GPU.

Ten interactions were measured using Python's `time.perf_counter()`, resulting in an average server-side response time of 0.612 seconds.

The cache was initially unpopulated. Measurements included application processing and visualization generation but excluded browser rendering, network delays, and live model training.

Live training execution time depends on experimental settings, hardware resources, and server workload.

## Limitations

- Satellite clients and communication conditions are simulated rather than derived from operational satellite networks.
- Live training uses compact CNN architectures and a limited EuroSAT subset to accommodate available computing resources.
- Cloud hosting resources restrict the scale and concurrency of training experiments.
- Reported held-out accuracy represents validation performance rather than an independent final test result.
- Recorded single-seed experiments do not establish statistically generalizable conclusions.
- AI tutor availability depends on the external inference service and API usage limits.
- Formal educational effectiveness has not been established through a controlled user study.

## Future Work

Potential improvements include:

- Orbit-derived satellite contact windows
- More realistic communication and hardware models
- Larger training datasets and dedicated computing resources
- Repeated experiments with uncertainty visualizations
- Improved mobile layouts and visualization accessibility
- Persistent experiment history
- Formal usability and educational evaluation

## Team Contributions

### Miguel Ayala

- Experimental backend development
- Recorded EuroSAT parameter studies
- Satellite-specific federated learning experiments
- Live EuroSAT Lab implementation
- Technical implementation and report assembly

### Dara Franklin

- Interactive educational modules
- Learning objectives and educational progression
- Knowledge checks and learning assessments
- Educational evaluation and usage scenarios

### Riley Erskine

- Streamlit website interface development
- Experimental results integration and interactive visualizations
- AI tutor integration
- Website deployment
- Interface response-time testing
- Final demonstration video coordination and editing

## Acknowledgments and References

This project uses the following datasets, frameworks, and research resources:

- [EuroSAT Dataset](https://github.com/phelber/EuroSAT)
- [PyTorch](https://pytorch.org/)
- [Streamlit](https://streamlit.io/)
- [Plotly](https://plotly.com/python/)
- [NumPy](https://numpy.org/)
- [Pandas](https://pandas.pydata.org/)
- [Groq](https://groq.com/)
- [Federated Averaging — McMahan et al., 2017](https://proceedings.mlr.press/v54/mcmahan17a.html)
- [FedSpace: An Efficient Federated Learning Framework at Satellites and Ground Stations](https://arxiv.org/abs/2202.01267)
- [Transformer Explainer](https://poloclub.github.io/transformer-explainer/)
- [Diffusion Explainer](https://poloclub.github.io/diffusion-explainer/)

SatFL Explorer was developed as a final course project for ECE 425/525 — Visual AI at the University of Arizona.
