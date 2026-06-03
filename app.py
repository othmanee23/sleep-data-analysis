from __future__ import annotations

import streamlit as st

from utils.data_loader import ensure_session_state, get_cleaned_dataset, get_original_dataset
from utils.error_handler import inject_app_css, render_academic_sidebar, render_page_header
from utils.statistics import dataset_overview


st.set_page_config(page_title="Sleep Data Analysis", layout="wide")
ensure_session_state()
inject_app_css()


def render_sidebar() -> None:
    st.sidebar.title("Sleep Data Analysis")
    st.sidebar.caption("Medical Data Science with Python")
    render_academic_sidebar()

    original_df = get_original_dataset()
    cleaned_df = get_cleaned_dataset()

    if cleaned_df is not None:
        overview = dataset_overview(cleaned_df)
        st.sidebar.metric("Rows", overview["rows"])
        st.sidebar.metric("Columns", overview["columns"])
        st.sidebar.metric("Missing Values", overview["missing_values"])
        st.sidebar.metric("Duplicate Rows", overview["duplicate_rows"])
    else:
        st.sidebar.info("Load a CSV file or the sample dataset from the Data Import page.")

    st.sidebar.markdown("### Workflow")
    st.sidebar.markdown(
        """
        1. Import dataset
        2. Explore data
        3. Clean and preprocess
        4. Visualize indicators
        5. Export results
        """
    )

    if original_df is not None and cleaned_df is not None:
        st.sidebar.markdown("### Session State")
        st.sidebar.write(f"Processing steps: {len(st.session_state.processing_history)}")
        st.sidebar.write(f"Generated charts: {len(st.session_state.generated_charts)}")
        st.sidebar.write(f"Prepared exports: {len(st.session_state.export_files)}")


render_sidebar()

render_page_header(
    "Medical Data Science with Python: Sleep Data Analysis",
    "A modular academic Streamlit platform for importing, exploring, preprocessing, visualizing, and exporting sleep-related datasets.",
)

left, right = st.columns([1.4, 1])

with left:
    st.markdown(
        """
        This workspace is designed for descriptive medical data analysis. It supports end-to-end academic workflows for
        sleep datasets, including data quality inspection, statistical summaries, preprocessing operations, interactive
        dashboards, and exportable outputs for reports or classroom demonstrations.
        """
    )
    st.markdown(
        """
        Use the pages in the sidebar to move through the workflow. The app keeps the original dataset, cleaned dataset,
        preprocessing history, generated charts, and export artifacts in `session_state`.
        """
    )

with right:
    st.markdown("### Current Status")
    cleaned_df = get_cleaned_dataset()
    if cleaned_df is None:
        st.warning("No dataset loaded yet. Start with the Data Import page.")
    else:
        overview = dataset_overview(cleaned_df)
        metrics = st.columns(2)
        metrics[0].metric("Rows", overview["rows"])
        metrics[1].metric("Columns", overview["columns"])
        metrics[0].metric("Missing Values", overview["missing_values"])
        metrics[1].metric("Duplicate Rows", overview["duplicate_rows"])

st.markdown("### Recommended Navigation")
nav_cols = st.columns(5)
steps = [
    ("1", "Home"),
    ("2", "Data Import"),
    ("3", "Exploratory Analysis"),
    ("4", "Preprocessing"),
    ("5", "Visualizations"),
]
for column, (step, label) in zip(nav_cols, steps):
    with column:
        st.markdown(f"**{step}. {label}**")

st.markdown("### Academic Scope")
st.info(
    "This application is intended for educational and analytical use only. It does not make clinical decisions or medical diagnoses."
)
