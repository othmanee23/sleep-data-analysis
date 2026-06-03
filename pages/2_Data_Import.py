from __future__ import annotations

from datetime import date

import streamlit as st

from utils.data_loader import (
    append_record_to_active_dataset,
    categorical_columns,
    ensure_session_state,
    load_sample_data,
    load_uploaded_csv,
    numeric_columns,
    set_active_dataset,
)
from utils.error_handler import (
    inject_app_css,
    render_academic_sidebar,
    render_empty_state,
    render_exception,
    render_page_header,
    validate_uploaded_file,
)
from utils.statistics import column_type_summary, dataset_overview, descriptive_statistics


st.set_page_config(page_title="Data Import | Sleep Data Analysis", layout="wide")
ensure_session_state()
inject_app_css()
render_academic_sidebar()

render_page_header(
    "Data Import",
    "Upload a CSV dataset or use the sample sleep dataset. Review structure, data types, missing values, duplicates, memory usage, and descriptive statistics.",
)


def render_dataset_profile(dataframe) -> None:
    overview = dataset_overview(dataframe)
    metric_cols = st.columns(8)
    metric_cols[0].metric("Rows", overview["rows"])
    metric_cols[1].metric("Columns", overview["columns"])
    metric_cols[2].metric("Numeric", overview["numeric_columns"])
    metric_cols[3].metric("Categorical", overview["categorical_columns"])
    metric_cols[4].metric("Missing", overview["missing_values"])
    metric_cols[5].metric("Duplicates", overview["duplicate_rows"])
    metric_cols[6].metric("Memory (MB)", overview["memory_usage_mb"])
    metric_cols[7].metric("Preview Rows", min(10, overview["rows"]))

    st.markdown("### Dataset Preview")
    st.dataframe(dataframe.head(10), width="stretch")

    left, right = st.columns(2)
    with left:
        st.markdown("### Column Types")
        st.dataframe(column_type_summary(dataframe), width="stretch")
        st.markdown("### Numerical Columns")
        st.write(numeric_columns(dataframe) or "No numerical columns found.")
    with right:
        st.markdown("### Descriptive Statistics")
        stats_df = descriptive_statistics(dataframe)
        if stats_df.empty:
            render_empty_state("No numerical columns are available for descriptive statistics.")
        else:
            st.dataframe(stats_df, width="stretch")
        st.markdown("### Categorical Columns")
        st.write(categorical_columns(dataframe) or "No categorical columns found.")


upload_col, sample_col = st.columns([2, 1])
with upload_col:
    uploaded_file = st.file_uploader("Upload a CSV dataset", type=["csv"])
with sample_col:
    st.markdown("### Demo Data")
    if st.button("Load Sample Sleep Dataset", width="stretch"):
        try:
            progress = st.progress(0, text="Loading sample dataset...")
            progress.progress(35, text="Reading CSV file...")
            sample_df = load_sample_data()
            progress.progress(75, text="Initializing session state...")
            set_active_dataset(sample_df, "sample_sleep_data.csv")
            progress.progress(100, text="Sample dataset ready.")
            st.success("Sample sleep dataset loaded successfully.")
        except Exception as exc:
            render_exception("Could not load the sample dataset", exc)

if uploaded_file is not None:
    try:
        validate_uploaded_file(uploaded_file)
        progress = st.progress(0, text="Validating uploaded CSV...")
        progress.progress(30, text="Reading uploaded file...")
        dataframe = load_uploaded_csv(uploaded_file)
        progress.progress(75, text="Saving dataset in session...")
        set_active_dataset(dataframe, uploaded_file.name)
        progress.progress(100, text="Dataset ready.")
        st.success(f"Dataset loaded successfully: {uploaded_file.name}")
    except Exception as exc:
        render_exception("File import failed", exc)

current_df = st.session_state.get("cleaned_dataset")
if current_df is None:
    render_empty_state("Please upload a dataset first.")
else:
    render_dataset_profile(current_df)

st.markdown("### Manual Tabular Sleep Record Form")
st.caption("Use this academic demo form to add one tabular sleep-health observation to the active dataset.")

with st.form("manual_sleep_record_form", clear_on_submit=False):
    form_cols = st.columns(4)
    with form_cols[0]:
        sleep_date = st.date_input("Sleep Date", value=date.today())
        age = st.number_input("Age", min_value=1, max_value=120, value=30)
        gender = st.selectbox("Gender", ["Female", "Male", "Other"])
    with form_cols[1]:
        occupation = st.text_input("Occupation", value="Student")
        sleep_duration = st.number_input("Sleep Duration", min_value=0.0, max_value=24.0, value=7.0, step=0.1)
        quality = st.slider("Quality of Sleep", min_value=1, max_value=10, value=7)
    with form_cols[2]:
        stress = st.slider("Stress Level", min_value=1, max_value=10, value=5)
        physical_activity = st.number_input("Physical Activity Level", min_value=0, max_value=300, value=45)
        heart_rate = st.number_input("Heart Rate", min_value=30, max_value=220, value=72)
    with form_cols[3]:
        daily_steps = st.number_input("Daily Steps", min_value=0, max_value=50000, value=8000)
        bmi_category = st.selectbox("BMI Category", ["Normal", "Overweight", "Obese", "Underweight"])
        sleep_disorder = st.selectbox("Sleep Disorder", ["None", "Insomnia", "Sleep Apnea", "Other"])

    blood_pressure = st.text_input("Blood Pressure", value="120/80")
    submitted = st.form_submit_button("Add Record to Dataset")

if submitted:
    record = {
        "Sleep Date": sleep_date.isoformat(),
        "Age": age,
        "Gender": gender,
        "Occupation": occupation,
        "Sleep Duration": sleep_duration,
        "Quality of Sleep": quality,
        "Stress Level": stress,
        "Physical Activity Level": physical_activity,
        "Heart Rate": heart_rate,
        "Daily Steps": daily_steps,
        "BMI Category": bmi_category,
        "Blood Pressure": blood_pressure,
        "Sleep Disorder": sleep_disorder,
    }
    append_record_to_active_dataset(record)
    st.success("Manual tabular sleep record added to the active dataset.")
    st.rerun()
