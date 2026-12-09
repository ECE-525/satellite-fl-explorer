"""Additional measured satellite-communication study views for Satellite FL Explorer.

This module displays recorded EuroSAT model validation curves under SIMULATED
satellite contact schedules. These studies are event-driven / asynchronous,
not the original synchronous 50-round FedAvg studies.

Dependencies: streamlit, pandas, plotly (already used by the main website).
Data: experiments/results/async_pilot/{01_contact_frequency,02_staleness_policy}.
"""
from __future__ import annotations

import json
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st


ASYNC_DATA_ROOT = Path(__file__).resolve().parents[1] / "experiments" / "results" / "async_pilot"

ASYNC_STUDY_DEFS = {
    "contact_frequency": {
        "title": "6. Satellite contact frequency",
        "folder": "01_contact_frequency",
        "parameter": "Contact schedule balance",
        "description": (
            "Satellites cannot always reach the ground station. In these experiments, "
            "the contact opportunities are distributed equally, slightly unevenly, "
            "or strongly unevenly across four clients. Compare how updates arrive "
            "and how validation accuracy/loss evolve over simulated time."
        ),
        "fixed": "4 clients · 3,000 training images · Dirichlet α=0.5 · 1 local epoch · constant mixing · 400 simulated hours",
    },
    "staleness_policy": {
        "title": "7. Stale update handling",
        "folder": "02_staleness_policy",
        "parameter": "Staleness-handling policy",
        "description": (
            "An update may arrive after the global model has moved on. Compare constant "
            "mixing, inverse-staleness weighting, exponential decay, and rejecting updates "
            "older than the configured staleness threshold. The measured outcome depends "
            "on the dataset and schedule; no policy is guaranteed to be best."
        ),
        "fixed": "4 clients · 3,000 training images · Dirichlet α=0.5 · 1 local epoch · strongly uneven contacts · 400 simulated hours",
    },
}


@st.cache_data(show_spinner=False)
def _read_csv(study_key: str, filename: str) -> pd.DataFrame:
    if study_key not in ASYNC_STUDY_DEFS:
        raise KeyError(f"Unknown asynchronous study: {study_key}")
    if filename not in {
        "summary.csv", "update_curves.csv", "client_summary.csv", "contact_profiles.csv", "contact_schedule.csv"
    }:
        raise ValueError("Unsupported results CSV file")
    file = ASYNC_DATA_ROOT / ASYNC_STUDY_DEFS[study_key]["folder"] / filename
    return pd.read_csv(file)


@st.cache_data(show_spinner=False)
def _load_json(study_key: str, json_filename: str) -> dict:
    folder = ASYNC_DATA_ROOT / ASYNC_STUDY_DEFS[study_key]["folder"]
    path = (folder / json_filename).resolve()
    if not path.is_relative_to(folder.resolve()):
        raise ValueError("Result file path is outside its study folder")
    return json.loads(path.read_text(encoding="utf-8"))


def _plot_curves(curves: pd.DataFrame, x_col: str, study_key: str) -> None:
    x_label = "Server aggregations / accepted updates" if x_col == "update" else "Simulated elapsed hours"
    left, right = st.columns(2)
    with left:
        fig = px.line(
            curves, x=x_col, y="accuracy", color="case",
            title="Global validation accuracy", labels={x_col: x_label, "accuracy": "Validation accuracy", "case": "Configuration"},
        )
        fig.update_yaxes(tickformat=".0%", range=[0, 1])
        fig.update_layout(height=390, margin=dict(l=5, r=5, t=55, b=5))
        st.plotly_chart(fig, use_container_width=True, key=f"async_accuracy_{study_key}_{x_col}")
    with right:
        fig = px.line(
            curves, x=x_col, y="loss", color="case",
            title="Global cross-entropy validation loss", labels={x_col: x_label, "loss": "Validation loss", "case": "Configuration"},
        )
        fig.update_layout(height=390, margin=dict(l=5, r=5, t=55, b=5))
        st.plotly_chart(fig, use_container_width=True, key=f"async_loss_{study_key}_{x_col}")


def _contact_profile(study_key: str, case: str) -> None:
    data = _read_csv(study_key, "contact_profiles.csv")
    data = data[data["case"].astype(str) == case].copy()
    if data.empty:
        return
    data["satellite"] = data["client_id"].map(lambda n: f"Satellite {int(n)+1}")
    fig = px.bar(
        data, x="satellite", y="scheduled_contacts_per_day", text="scheduled_contacts_per_day",
        title="Scheduled contact opportunities per simulated day",
        labels={"satellite": "Client", "scheduled_contacts_per_day": "Scheduled contacts / day"},
    )
    fig.update_traces(texttemplate="%{text:.2f}", textposition="outside", cliponaxis=False)
    fig.update_layout(height=315, margin=dict(l=5, r=5, t=55, b=5), showlegend=False)
    st.plotly_chart(fig, use_container_width=True, key=f"async_contacts_{study_key}")
    st.caption("These opportunities come from the simulated contact schedules; they are not measured ground-station passes or real orbital visibility.")


def _contact_schedule(study_key: str, case: str) -> None:
    with st.expander("Inspect the simulated ground-contact timeline", expanded=False):
        st.caption("Blue cells represent simulated visibility for a client in a 10-minute time slot. Change the window to inspect a different part of the 400-hour scenario.")
        start, end = st.slider(
            "Simulated time window (hours)", min_value=0, max_value=400,
            value=(0, 48), step=1, key=f"async_window_{study_key}",
        )
        if start >= end:
            st.info("Choose a time range with a nonzero width.")
            return
        frame = _read_csv(study_key, "contact_schedule.csv")
        frame = frame[(frame["case"].astype(str) == case) & frame["time_hours"].between(start, end)].copy()
        if frame.empty:
            st.info("There are no contact samples in this window.")
            return
        matrix = frame.pivot_table(index="client_id", columns="time_hours", values="visible", aggfunc="max")
        matrix = matrix.sort_index().sort_index(axis=1).fillna(0).astype(int)
        fig = px.imshow(
            matrix.to_numpy(), x=matrix.columns.to_list(),
            y=[f"Satellite {int(cid)+1}" for cid in matrix.index],
            color_continuous_scale=[[0, "#EAF1F9"], [1, "#1677F2"]],
            zmin=0, zmax=1, aspect="auto",
            labels={"x": "Simulated elapsed hours", "y": "Client", "color": "Visible"},
            title="Simulated satellite-to-ground visibility",
        )
        fig.update_layout(height=310, margin=dict(l=5, r=5, t=55, b=5), coloraxis_colorbar={"tickvals": [0, 1], "ticktext": ["No", "Yes"]})
        st.plotly_chart(fig, use_container_width=True, key=f"async_contact_heatmap_{study_key}")


def _staleness_detail(study_key: str, curves: pd.DataFrame) -> None:
    st.markdown("#### Update staleness and aggregation mixing")
    st.caption("Staleness counts how many server versions have passed since an update's local model was downloaded. The mixing weight is the recorded contribution scale for accepted updates.")
    a, b = st.columns(2)
    with a:
        fig = px.line(
            curves, x="update", y="staleness_mean", color="case",
            title="Recorded staleness by server update",
            labels={"update": "Server update", "staleness_mean": "Average staleness", "case": "Policy"},
        )
        fig.update_layout(height=350, margin=dict(l=5, r=5, t=55, b=5))
        st.plotly_chart(fig, use_container_width=True, key=f"async_staleness_{study_key}")
    with b:
        fig = px.line(
            curves, x="update", y="mixing_weight", color="case",
            title="Applied mixing weight by server update",
            labels={"update": "Server update", "mixing_weight": "Mixing weight", "case": "Policy"},
        )
        fig.update_layout(height=350, margin=dict(l=5, r=5, t=55, b=5))
        st.plotly_chart(fig, use_container_width=True, key=f"async_mixing_{study_key}")


def render_async_study(study_key: str) -> dict | None:
    """Render either asynchronous study inside the app's existing study selector."""
    if study_key not in ASYNC_STUDY_DEFS:
        st.error(f"Unknown study: {study_key}")
        return
    info = ASYNC_STUDY_DEFS[study_key]
    st.markdown(f"### {info['parameter']}")
    st.write(info["description"])
    st.caption(f"Controlled conditions: {info['fixed']}")
    # st.info(
    #     "**Different experiment type:** These are recorded EuroSAT model-training/validation results "
    #     "with **simulated satellite communication windows** and asynchronous server updates. "
    #     "They cover up to **400 simulated hours** and around 250 server aggregations, not the "
    #     "50 synchronous rounds in the first five parameter studies. Curves are **validation**, "
    #     "not held-out test results. Selecting cases does not rerun training."
    # )
    try:
        summaries = _read_csv(study_key, "summary.csv")
        curves = _read_csv(study_key, "update_curves.csv")
    except (OSError, ValueError) as exc:
        st.error(f"Could not load {info['folder']}: {exc}. Check experiments/results/async_pilot/.")
        return
    case_list = summaries["case"].astype(str).tolist()
    visible = st.multiselect(
        "Configurations to compare", options=case_list, default=case_list,
        key=f"async_visible_{study_key}",
    )
    x_axis = st.radio(
        "Compare by", ["Server updates", "Simulated elapsed hours"], horizontal=True,
        key=f"async_axis_{study_key}",
        help="Compare either equal numbers of accepted global updates or the time at which each update occurs in the simulated contact schedule.",
    )
    if visible:
        subset = curves[curves["case"].isin(visible)].copy()
        _plot_curves(subset, "update" if x_axis == "Server updates" else "simulated_elapsed_hours", study_key)
    else:
        st.warning("Select one or more configurations to show the recorded curves.")

    st.markdown("#### Final recorded results (400 simulated hours)")
    summary_columns = [
        "case", "final_validation_accuracy", "final_validation_loss", "accepted_uploads",
        "time_to_target_hours", "average_staleness", "rejected_uploads",
    ]
    table = summaries[summaries["case"].isin(visible)][summary_columns].copy()
    table = table.rename(columns={
        "case": "Configuration", "final_validation_accuracy": "Validation accuracy",
        "final_validation_loss": "Validation loss", "accepted_uploads": "Accepted updates",
        "time_to_target_hours": "Hours to target", "average_staleness": "Average staleness",
        "rejected_uploads": "Rejected uploads",
    })
    if not table.empty:
        st.dataframe(
            table.style.format({"Validation accuracy": "{:.1%}", "Validation loss": "{:.3f}", "Hours to target": "{:.1f}", "Average staleness": "{:.2f}"}),
            use_container_width=True, hide_index=True,
        )
    else:
        st.caption("Select configurations above to display their final results.")

    left, right = st.columns([1, 1])
    max_update = int(curves["update"].max())
    with left:
        selected_update = st.slider(
            "Inspect a server update", 0, max_update, min(125, max_update), 1,
            key=f"async_inspect_{study_key}",
        )
    with right:
        focus_case = st.selectbox("Inspect one configuration", case_list, key=f"async_case_{study_key}")
    case_curve = curves[curves["case"] == focus_case].sort_values("update")
    case_at_update = case_curve[case_curve["update"] <= selected_update]
    if not case_at_update.empty:
        point = case_at_update.iloc[-1]
        st.markdown(f"**{focus_case} — update {int(point['update'])}:** validation accuracy "
                    f"**{float(point['accuracy']):.1%}**, loss **{float(point['loss']):.3f}**, "
                    f"at **{float(point['simulated_elapsed_hours']):.1f} simulated hours**. ")
        if int(point["update"]) != selected_update:
            st.caption(f"This case stopped at update {int(point['update'])}; it has no measurement at update {selected_update}.")

    st.markdown("#### Inside the selected communication experiment")
    _contact_profile(study_key, focus_case)
    if study_key == "staleness_policy":
        filtered = curves[curves["case"].isin(visible)]
        if not filtered.empty:
            _staleness_detail(study_key, filtered)
    with st.expander("Client uploads and training-image allocations", expanded=False):
        clients = _read_csv(study_key, "client_summary.csv")
        clients = clients[clients["case"].astype(str) == focus_case].copy()
        if not clients.empty:
            clients["client_id"] = clients["client_id"].map(lambda i: f"Satellite {int(i)+1}")
            st.dataframe(clients.drop(columns=["case"]), hide_index=True, use_container_width=True)
    _contact_schedule(study_key, focus_case)
    record = {}
    with st.expander("Experiment configuration and scientific limitations", expanded=False):
        row = summaries[summaries["case"] == focus_case].iloc[0]
        path = Path(str(row["json_path"]))
        try:
            record = _load_json(study_key, path.name)
        except (OSError, ValueError, json.JSONDecodeError):
            st.caption("The corresponding detailed JSON record could not be opened.")
        else:
            st.json(record.get("config", {}))
            st.caption(f"Recorded source: {record.get('result_source', 'unknown')} · "
                       f"Metric split: {record.get('update_metric_split', 'unknown')} · "
                       f"Final test metrics: {record.get('final_test_metrics')}")
    st.caption(
        "Data source: supplied satellite-communication pilot CSV/JSON files. Real local EuroSAT "
        "model training and validation; simulated ground contacts and elapsed time. "
        "These runs use a single recorded seed (42), not replicated confidence intervals."
    )

    return {
        "result_source": "measured",
        "round_metric_split": "validation",
        "config": {**{k: v for k, v in record.get("config", {}).items() if k != "visibility"}, "study": study_key, "case": focus_case, "num_clients": 4,
                   "mode": "Asynchronous", "rounds": int(case_curve["update"].max()),
                   "selected_round": int(case_at_update.iloc[-1]["update"]) if not case_at_update.empty else None},
        "metrics": {"steps": case_curve["update"].astype(int).tolist(),
                    "global_accuracy": case_curve["accuracy"].astype(float).tolist(),
                    "global_loss": case_curve["loss"].astype(float).tolist()},
        "selected_round_metrics": {"update": int(case_at_update.iloc[-1]["update"]), "accuracy": float(case_at_update.iloc[-1]["accuracy"]), "loss": float(case_at_update.iloc[-1]["loss"])} if not case_at_update.empty else None,
        "final_test_metrics": None,
    }
