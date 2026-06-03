from __future__ import annotations

import streamlit as st

from utils.data_loader import ensure_session_state, get_working_dataset, numeric_columns
from utils.error_handler import inject_app_css, render_academic_sidebar, render_empty_state, render_page_header
from utils.statistics import (
    correlation_matrix,
    descriptive_statistics,
    duplicate_rows,
    missing_values_summary,
    strongest_correlations,
)
from utils.visualization import (
    create_bar_chart,
    create_boxplot,
    create_correlation_heatmap,
    create_density_plot,
    create_histogram,
    create_missing_values_chart,
    create_pie_chart,
    create_scatter,
)


st.set_page_config(page_title="EDA | Sleep Data Analysis", layout="wide")
ensure_session_state()
inject_app_css()
render_academic_sidebar()

render_page_header(
    "Exploratory Data Analysis",
    "Dynamic statistical summaries, distributions, correlations, and data quality diagnostics for the active dataset.",
)

dataset_mode = st.radio(
    "Select dataset version",
    options=["Cleaned Dataset", "Original Dataset"],
    horizontal=True,
)
dataframe = get_working_dataset(prefer_cleaned=dataset_mode == "Cleaned Dataset")

if dataframe is None:
    render_empty_state("Please upload a dataset first.")
    st.stop()

numeric_cols = numeric_columns(dataframe)
categorical_cols = [column for column in dataframe.columns if column not in numeric_cols]

stats_tab, correlation_tab, distribution_tab, quality_tab = st.tabs(
    ["Statistical Analysis", "Correlation Analysis", "Distribution Analysis", "Data Quality"]
)

with stats_tab:
    st.markdown("### Numerical Statistics")
    stats_df = descriptive_statistics(dataframe)
    if stats_df.empty:
        render_empty_state("No numerical columns are available for statistical analysis.")
    else:
        selected_cols = st.multiselect("Select numerical columns", numeric_cols, default=numeric_cols[: min(6, len(numeric_cols))])
        if selected_cols:
            st.dataframe(stats_df.loc[selected_cols], width="stretch")
        else:
            render_empty_state("Select at least one numerical column.")

with correlation_tab:
    st.markdown("### Correlation Matrix")
    corr_df = correlation_matrix(dataframe)
    if corr_df.empty:
        render_empty_state("At least two numerical columns are required for correlation analysis.")
    else:
        heatmap = create_correlation_heatmap(corr_df)
        st.plotly_chart(heatmap, width="stretch")

        insights = strongest_correlations(corr_df)
        left, right = st.columns(2)
        with left:
            st.markdown("**Strongest Positive Correlations**")
            for label, value in insights["positive"]:
                st.write(f"- {label}: {value}")
        with right:
            st.markdown("**Strongest Negative Correlations**")
            for label, value in insights["negative"]:
                st.write(f"- {label}: {value}")

with distribution_tab:
    st.markdown("### Dynamic Distribution Analysis")
    chart_type = st.selectbox(
        "Chart type",
        ["Histogram", "Boxplot", "Density Plot", "Scatter Plot", "Bar Chart", "Pie Chart"],
    )

    x_col = st.selectbox("X column", options=dataframe.columns.tolist(), index=0)
    y_candidates = numeric_cols if numeric_cols else dataframe.columns.tolist()
    y_col = st.selectbox("Y column", options=y_candidates, index=0 if y_candidates else None)
    color_options = ["None"] + categorical_cols + numeric_cols
    color_col = st.selectbox("Color / Category column", options=color_options)
    color_value = None if color_col == "None" else color_col

    figure = None
    if chart_type == "Histogram":
        figure = create_histogram(dataframe, x_col, color=color_value)
    elif chart_type == "Boxplot":
        figure = create_boxplot(dataframe, x_col if x_col in categorical_cols else None, y_col, color=color_value)
    elif chart_type == "Density Plot":
        figure = create_density_plot(dataframe, x_col, color=color_value)
    elif chart_type == "Scatter Plot":
        figure = create_scatter(dataframe, x_col, y_col, color=color_value)
    elif chart_type == "Bar Chart":
        figure = create_bar_chart(dataframe, x_col, y_col if y_col in numeric_cols else None, color=color_value)
    elif chart_type == "Pie Chart":
        figure = create_pie_chart(dataframe, x_col)

    if figure is not None:
        st.plotly_chart(figure, width="stretch")

with quality_tab:
    missing_df = missing_values_summary(dataframe)
    duplicate_df = duplicate_rows(dataframe)

    left, right = st.columns(2)
    with left:
        st.markdown("### Missing Values")
        st.dataframe(missing_df, width="stretch")
        if (missing_df["missing_count"] > 0).any():
            st.plotly_chart(create_missing_values_chart(missing_df), width="stretch")
        else:
            render_empty_state("No missing values detected.")

    with right:
        st.markdown("### Duplicate Analysis")
        st.metric("Duplicate Rows", int(dataframe.duplicated().sum()))
        if duplicate_df.empty:
            render_empty_state("No duplicate rows found.")
        else:
            st.dataframe(duplicate_df, width="stretch")
