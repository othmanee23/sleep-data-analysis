from __future__ import annotations

import streamlit as st

from utils.data_loader import ensure_session_state, get_cleaned_dataset, get_original_dataset, register_export_file
from utils.error_handler import inject_app_css, render_academic_sidebar, render_empty_state, render_page_header
from utils.export import (
    build_academic_project_report,
    build_export_bundle,
    build_markdown_report,
    build_video_demo_script,
    save_export_bundle,
)


st.set_page_config(page_title="Export | Sleep Data Analysis", layout="wide")
ensure_session_state()
inject_app_css()
render_academic_sidebar()

render_page_header(
    "Export",
    "Download cleaned data, descriptive statistics, analysis reports, and saved chart images with academic-friendly filenames.",
)

original_df = get_original_dataset()
cleaned_df = get_cleaned_dataset()

if original_df is None or cleaned_df is None:
    render_empty_state("Please upload a dataset first.")
    st.stop()

generated_charts = st.session_state.get("generated_charts", [])
export_bundle = build_export_bundle(original_df, cleaned_df, st.session_state.processing_history, generated_charts)

csv_bytes = export_bundle["cleaned_sleep_data.csv"]
excel_bytes = export_bundle["cleaned_sleep_data.xlsx"]
stats_bytes = export_bundle["descriptive_statistics.csv"]
report_text = build_markdown_report(original_df, cleaned_df, st.session_state.processing_history)
report_bytes = export_bundle["sleep_analysis_report.md"]
academic_report_text = build_academic_project_report(original_df, cleaned_df, st.session_state.processing_history)
academic_report_bytes = export_bundle["academic_project_report.md"]
video_script_text = build_video_demo_script()
video_script_bytes = export_bundle["video_demo_script.md"]

progress = st.progress(0, text="Preparing export files...")
for index, (filename, content) in enumerate(export_bundle.items(), start=1):
    register_export_file(filename, content)
    progress.progress(min(95, int((index / len(export_bundle)) * 95)), text=f"Prepared {filename}")

written_files = save_export_bundle(export_bundle)
progress.progress(100, text="Export files generated.")
st.success(f"Generated {len(written_files)} file(s) in the exports folder.")

download_cols = st.columns(3)
with download_cols[0]:
    st.download_button("Download Cleaned CSV", data=csv_bytes, file_name="cleaned_sleep_data.csv", mime="text/csv")
with download_cols[1]:
    st.download_button(
        "Download Cleaned Excel",
        data=excel_bytes,
        file_name="cleaned_sleep_data.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    )
with download_cols[2]:
    st.download_button("Download Statistics CSV", data=stats_bytes, file_name="descriptive_statistics.csv", mime="text/csv")

report_cols = st.columns(3)
with report_cols[0]:
    st.download_button("Download Markdown Report", data=report_bytes, file_name="sleep_analysis_report.md", mime="text/markdown")
with report_cols[1]:
    st.download_button("Download Academic Report", data=academic_report_bytes, file_name="academic_project_report.md", mime="text/markdown")
with report_cols[2]:
    st.download_button("Download Video Script", data=video_script_bytes, file_name="video_demo_script.md", mime="text/markdown")

report_tab, academic_tab, video_tab = st.tabs(["Analysis Report", "Academic Report", "Video Demo Script"])
with report_tab:
    st.code(report_text, language="markdown")
with academic_tab:
    st.code(academic_report_text, language="markdown")
with video_tab:
    st.code(video_script_text, language="markdown")

st.markdown("### Saved Charts")
if not generated_charts:
    render_empty_state("No charts have been saved from the Visualizations page.")
else:
    for chart in reversed(generated_charts):
        st.markdown(f"#### {chart['name']}")
        if chart.get("png_bytes"):
            filename = f"{chart['name'].lower().replace(' ', '_')}.png"
            register_export_file(filename, chart["png_bytes"])
            st.download_button(
                f"Download {chart['name']} PNG",
                data=chart["png_bytes"],
                file_name=filename,
                mime="image/png",
                key=f"export_chart_{chart['id']}",
            )
        else:
            st.info(f"PNG export is not available for '{chart['name']}' in this runtime.")

st.markdown("### Generated Files on Disk")
st.dataframe(
    [{"path": str(path), "filename": path.name} for path in written_files],
    width="stretch",
)

st.markdown("### Export Registry")
st.dataframe(
    [{"filename": key, "content_type": type(value).__name__} for key, value in st.session_state.export_files.items()],
    width="stretch",
)
