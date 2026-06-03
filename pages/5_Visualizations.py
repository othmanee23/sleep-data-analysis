from __future__ import annotations

import streamlit as st

from utils.data_loader import ensure_session_state, get_cleaned_dataset, store_chart
from utils.error_handler import inject_app_css, render_academic_sidebar, render_empty_state, render_page_header
from utils.visualization import (
    create_bar_chart,
    create_boxplot,
    create_correlation_heatmap,
    create_histogram,
    create_line_chart,
    create_pie_chart,
    create_scatter,
    export_plotly_png,
)
from utils.statistics import correlation_matrix


st.set_page_config(page_title="Visualizations | Sleep Data Analysis", layout="wide")
ensure_session_state()
inject_app_css()
render_academic_sidebar()

render_page_header(
    "Visualizations",
    "Interactive dashboard for sleep indicators, comparative analysis, and custom chart generation with export support when static image conversion is available.",
)

dataframe = get_cleaned_dataset()
if dataframe is None:
    render_empty_state("Please upload a dataset first.")
    st.stop()

numeric_cols = dataframe.select_dtypes(include="number").columns.tolist()
categorical_cols = dataframe.select_dtypes(exclude="number").columns.tolist()

preset_tab, custom_tab, gallery_tab = st.tabs(["Preset Dashboard", "Custom Builder", "Generated Charts"])

with preset_tab:
    chart_specs = [
        ("Sleep Duration Distribution", "Sleep Duration" in dataframe.columns, create_histogram(dataframe, "Sleep Duration") if "Sleep Duration" in dataframe.columns else None),
        ("Quality of Sleep by Occupation", {"Occupation", "Quality of Sleep"}.issubset(dataframe.columns), create_boxplot(dataframe, "Occupation", "Quality of Sleep", color="Occupation") if {"Occupation", "Quality of Sleep"}.issubset(dataframe.columns) else None),
        ("Stress Level vs Sleep Quality", {"Stress Level", "Quality of Sleep"}.issubset(dataframe.columns), create_scatter(dataframe, "Stress Level", "Quality of Sleep", color="Sleep Disorder" if "Sleep Disorder" in dataframe.columns else None) if {"Stress Level", "Quality of Sleep"}.issubset(dataframe.columns) else None),
        ("Physical Activity vs Sleep Duration", {"Physical Activity Level", "Sleep Duration"}.issubset(dataframe.columns), create_scatter(dataframe, "Physical Activity Level", "Sleep Duration", color="BMI Category" if "BMI Category" in dataframe.columns else None) if {"Physical Activity Level", "Sleep Duration"}.issubset(dataframe.columns) else None),
        ("Heart Rate Distribution", "Heart Rate" in dataframe.columns, create_histogram(dataframe, "Heart Rate") if "Heart Rate" in dataframe.columns else None),
        ("Daily Steps vs Sleep Duration", {"Daily Steps", "Sleep Duration"}.issubset(dataframe.columns), create_scatter(dataframe, "Daily Steps", "Sleep Duration", color="Gender" if "Gender" in dataframe.columns else None) if {"Daily Steps", "Sleep Duration"}.issubset(dataframe.columns) else None),
        ("Sleep Disorder Distribution", "Sleep Disorder" in dataframe.columns, create_pie_chart(dataframe, "Sleep Disorder") if "Sleep Disorder" in dataframe.columns else None),
        ("Sleep Duration Timeline", {"Sleep Date", "Sleep Duration"}.issubset(dataframe.columns), create_line_chart(dataframe, "Sleep Date", "Sleep Duration", color="Sleep Disorder" if "Sleep Disorder" in dataframe.columns else None) if {"Sleep Date", "Sleep Duration"}.issubset(dataframe.columns) else None),
    ]

    rows = [chart_specs[i : i + 2] for i in range(0, len(chart_specs), 2)]
    for row in rows:
        columns = st.columns(len(row))
        for column_container, (title, available, figure) in zip(columns, row):
            with column_container:
                st.markdown(f"### {title}")
                if available and figure is not None:
                    st.plotly_chart(figure, width="stretch")
                else:
                    render_empty_state(f"Required columns are missing for: {title}.")

    st.markdown("### Correlation Heatmap")
    corr_df = correlation_matrix(dataframe)
    if corr_df.empty:
        render_empty_state("At least two numerical columns are required for a correlation heatmap.")
    else:
        st.plotly_chart(create_correlation_heatmap(corr_df), width="stretch")

    if categorical_cols and numeric_cols:
        st.markdown("### Comparative Boxplot")
        box_x = st.selectbox("Categorical grouping column", options=categorical_cols, key="preset_box_x")
        box_y = st.selectbox("Numerical value column", options=numeric_cols, key="preset_box_y")
        st.plotly_chart(create_boxplot(dataframe, box_x, box_y, color=box_x), width="stretch")

with custom_tab:
    st.markdown("### Custom Chart Builder")
    chart_type = st.selectbox("Chart type", ["Histogram", "Scatter", "Boxplot", "Bar", "Pie", "Line / Time Series"])
    x_col = st.selectbox("X column", options=dataframe.columns.tolist())
    y_col = st.selectbox("Y column", options=(numeric_cols if numeric_cols else dataframe.columns.tolist()))
    color_col = st.selectbox("Color / Category column", options=["None"] + dataframe.columns.tolist())
    chart_title = st.text_input("Chart title", value="Custom Sleep Data Chart")

    figure = None
    selected_color = None if color_col == "None" else color_col
    if chart_type == "Histogram":
        figure = create_histogram(dataframe, x_col, color=selected_color, title=chart_title)
    elif chart_type == "Scatter":
        figure = create_scatter(dataframe, x_col, y_col, color=selected_color, title=chart_title)
    elif chart_type == "Boxplot":
        box_x = x_col if x_col in categorical_cols else None
        figure = create_boxplot(dataframe, box_x, y_col, color=selected_color, title=chart_title)
    elif chart_type == "Bar":
        bar_y = y_col if y_col in numeric_cols else None
        figure = create_bar_chart(dataframe, x_col, bar_y, color=selected_color, title=chart_title)
    elif chart_type == "Pie":
        figure = create_pie_chart(dataframe, x_col, title=chart_title)
    elif chart_type == "Line / Time Series":
        figure = create_line_chart(dataframe, x_col, y_col, color=selected_color, title=chart_title)

    if figure is not None:
        st.plotly_chart(figure, width="stretch")
        png_bytes = export_plotly_png(figure)
        if st.button("Save Chart to Session"):
            store_chart(chart_title, figure, png_bytes=png_bytes)
            st.success("Chart saved to session.")
        if png_bytes:
            st.download_button("Download Chart as PNG", data=png_bytes, file_name="sleep_chart.png", mime="image/png")
        else:
            st.info("PNG export is not available in this runtime. The interactive chart is still stored in session.")

with gallery_tab:
    st.markdown("### Generated Charts")
    generated_charts = st.session_state.get("generated_charts", [])
    if not generated_charts:
        render_empty_state("No charts have been saved yet.")
    else:
        for chart in reversed(generated_charts):
            st.markdown(f"#### {chart['name']}")
            st.plotly_chart(chart["figure"], width="stretch")
            if chart.get("png_bytes"):
                st.download_button(
                    f"Download {chart['name']} as PNG",
                    data=chart["png_bytes"],
                    file_name=f"{chart['name'].lower().replace(' ', '_')}.png",
                    mime="image/png",
                    key=f"download_chart_{chart['id']}",
                )
