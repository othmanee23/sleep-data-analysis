from __future__ import annotations

import streamlit as st

from utils.data_loader import ensure_session_state, get_cleaned_dataset
from utils.error_handler import inject_app_css, render_academic_sidebar, render_empty_state, render_info_card, render_page_header
from utils.statistics import dataset_overview


st.set_page_config(page_title="Home | Sleep Data Analysis", layout="wide")
ensure_session_state()
inject_app_css()
render_academic_sidebar()

render_page_header(
    "Home",
    "Academic overview of the sleep data analysis platform, its objectives, and the current dataset status.",
)

st.markdown(
    """
    The project supports a full descriptive workflow for sleep-related biomedical data. It is structured for academic
    presentation: import a dataset, inspect its structure, clean and preprocess it, visualize sleep indicators, and
    export the resulting outputs for reporting or demonstration.
    """
)

st.success("Selected SDM topic: Sujet 13 - Analyse des donnees de sommeil / Sleep Health Dataset.")

workflow_cols = st.columns(5)
workflow_steps = [
    ("Import", "Upload a CSV file or load the built-in sample dataset."),
    ("Explore", "Inspect structure, data quality, descriptive statistics, and correlations."),
    ("Preprocess", "Handle missing values, duplicates, outliers, encoding, filtering, and scaling."),
    ("Visualize", "Review interactive sleep dashboards and comparative charts."),
    ("Export", "Download cleaned data, statistics, reports, and chart images when available."),
]
for column, (title, description) in zip(workflow_cols, workflow_steps):
    with column:
        render_info_card(title, title, description)

st.markdown("### Academic Objectives")
objective_cols = st.columns(3)
with objective_cols[0]:
    st.markdown("- Explore distributions and correlations in sleep-related variables")
    st.markdown("- Review data quality issues such as missing values and duplicates")
with objective_cols[1]:
    st.markdown("- Apply preprocessing operations suited to descriptive analysis")
    st.markdown("- Build interactive visual evidence for presentation")
with objective_cols[2]:
    st.markdown("- Export cleaned analytical artifacts")
    st.markdown("- Maintain a transparent processing history")

st.markdown("### Dataset Snapshot")
cleaned_df = get_cleaned_dataset()
if cleaned_df is None:
    render_empty_state("Please upload a dataset first.")
else:
    overview = dataset_overview(cleaned_df)
    metric_cols = st.columns(6)
    metric_cols[0].metric("Rows", overview["rows"])
    metric_cols[1].metric("Columns", overview["columns"])
    metric_cols[2].metric("Numeric Columns", overview["numeric_columns"])
    metric_cols[3].metric("Categorical Columns", overview["categorical_columns"])
    metric_cols[4].metric("Missing Values", overview["missing_values"])
    metric_cols[5].metric("Duplicate Rows", overview["duplicate_rows"])

    st.markdown("### Current Dataset Preview")
    st.dataframe(cleaned_df.head(15), width="stretch")

st.markdown("### Academic Note")
st.warning(
    "Results from this platform are descriptive and exploratory. They should not be interpreted as medical diagnosis or clinical advice."
)

with st.expander("PDF Rubric Alignment"):
    st.markdown(
        """
        - Interactive Streamlit web application
        - CSV import, sample data, and manual tabular form
        - Exploratory analysis, preprocessing, cleaning, visualization, and export
        - Dark mode, KPI cards, progress indicators, notifications, and session history
        - Academic report, video script, and checklist available in `docs/` and generated from the Export page
        """
    )
