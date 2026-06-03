from __future__ import annotations

import streamlit as st

from utils.data_loader import (
    add_processing_history,
    ensure_session_state,
    get_cleaned_dataset,
    get_original_dataset,
    numeric_columns,
    reset_cleaned_dataset,
    update_cleaned_dataset,
)
from utils.error_handler import inject_app_css, render_academic_sidebar, render_empty_state, render_exception, render_page_header
from utils.preprocessing import (
    change_column_dtype,
    compare_shapes,
    detect_outliers_iqr,
    drop_columns_with_missing,
    drop_rows_with_missing,
    drop_selected_columns,
    fill_categorical_missing,
    fill_numeric_missing,
    filter_rows,
    keep_only_columns,
    min_max_scale,
    one_hot_encode,
    remove_duplicates,
    remove_outliers_iqr,
    rename_column,
    sort_rows,
    z_score_standardize,
)
from utils.visualization import create_before_after_boxplot


st.set_page_config(page_title="Preprocessing | Sleep Data Analysis", layout="wide")
ensure_session_state()
inject_app_css()
render_academic_sidebar()

render_page_header(
    "Preprocessing",
    "Apply missing value handling, duplicate removal, outlier treatment, transformations, column management, filtering, and sorting while preserving a processing history.",
)

original_df = get_original_dataset()
cleaned_df = get_cleaned_dataset()

if original_df is None or cleaned_df is None:
    render_empty_state("Please upload a dataset first.")
    st.stop()


def apply_update(updated_df, description: str) -> None:
    update_cleaned_dataset(updated_df)
    add_processing_history(description)
    st.success(description)


comparison = compare_shapes(original_df, cleaned_df)
metric_cols = st.columns(6)
metric_cols[0].metric("Original Rows", comparison["original_rows"])
metric_cols[1].metric("Cleaned Rows", comparison["cleaned_rows"])
metric_cols[2].metric("Removed Rows", comparison["removed_rows"])
metric_cols[3].metric("Original Columns", comparison["original_columns"])
metric_cols[4].metric("Cleaned Columns", comparison["cleaned_columns"])
metric_cols[5].metric("Removed Columns", comparison["removed_columns"])

if st.button("Reset Cleaned Dataset to Original", width="content"):
    reset_cleaned_dataset()
    st.success("Cleaned dataset reset to the original dataset.")
    st.rerun()

preview_left, preview_right = st.columns(2)
with preview_left:
    st.markdown("### Original Dataset Preview")
    st.dataframe(original_df.head(10), width="stretch")
with preview_right:
    st.markdown("### Cleaned Dataset Preview")
    st.dataframe(cleaned_df.head(10), width="stretch")

numeric_cols = numeric_columns(cleaned_df)
categorical_cols = [column for column in cleaned_df.columns if column not in numeric_cols]

tabs = st.tabs(
    [
        "Missing Values",
        "Duplicates",
        "Outliers",
        "Transformations",
        "Columns",
        "Filtering",
        "History",
    ]
)

with tabs[0]:
    action = st.selectbox(
        "Missing value strategy",
        [
            "Drop rows with missing values",
            "Drop columns with missing values",
            "Fill numerical columns with mean",
            "Fill numerical columns with median",
            "Fill categorical columns with mode",
            "Fill selected columns with custom value",
        ],
    )
    target_cols = st.multiselect("Target columns", options=cleaned_df.columns.tolist(), default=cleaned_df.columns.tolist())
    custom_value = st.text_input("Custom fill value", value="")

    if st.button("Apply Missing Value Operation"):
        try:
            updated_df = cleaned_df.copy()
            if action == "Drop rows with missing values":
                updated_df = drop_rows_with_missing(cleaned_df)
            elif action == "Drop columns with missing values":
                updated_df = drop_columns_with_missing(cleaned_df)
            elif action == "Fill numerical columns with mean":
                updated_df = fill_numeric_missing(cleaned_df, target_cols, strategy="mean")
            elif action == "Fill numerical columns with median":
                updated_df = fill_numeric_missing(cleaned_df, target_cols, strategy="median")
            elif action == "Fill categorical columns with mode":
                updated_df = fill_categorical_missing(cleaned_df, target_cols, strategy="mode")
            elif action == "Fill selected columns with custom value":
                updated_df = fill_numeric_missing(cleaned_df, target_cols, strategy="custom", custom_value=custom_value)
                updated_df = fill_categorical_missing(updated_df, target_cols, strategy="custom", custom_value=custom_value)
            apply_update(updated_df, f"Applied missing value operation: {action}.")
            st.rerun()
        except Exception as exc:
            render_exception("Missing value operation failed", exc)

with tabs[1]:
    duplicate_count = int(cleaned_df.duplicated().sum())
    st.metric("Current duplicate rows", duplicate_count)
    if st.button("Remove Duplicated Rows"):
        try:
            updated_df = remove_duplicates(cleaned_df)
            apply_update(updated_df, "Removed duplicated rows from the cleaned dataset.")
            st.rerun()
        except Exception as exc:
            render_exception("Duplicate removal failed", exc)

with tabs[2]:
    selected_outlier_cols = st.multiselect("Columns for IQR outlier detection", options=numeric_cols, default=numeric_cols[: min(3, len(numeric_cols))])
    if selected_outlier_cols:
        outlier_summary = detect_outliers_iqr(cleaned_df, selected_outlier_cols)
        st.dataframe(outlier_summary, width="stretch")
        compare_col = st.selectbox("Column for before/after boxplot preview", options=selected_outlier_cols)
        preview_df = remove_outliers_iqr(cleaned_df, [compare_col])
        st.plotly_chart(create_before_after_boxplot(cleaned_df, preview_df, compare_col), width="stretch")

        if st.button("Remove Outliers from Selected Columns"):
            try:
                updated_df = remove_outliers_iqr(cleaned_df, selected_outlier_cols)
                apply_update(updated_df, f"Removed IQR outliers from columns: {', '.join(selected_outlier_cols)}.")
                st.rerun()
            except Exception as exc:
                render_exception("Outlier removal failed", exc)
    else:
        render_empty_state("Select at least one numerical column for outlier analysis.")

with tabs[3]:
    transform_action = st.selectbox(
        "Transformation",
        [
            "Normalization using Min-Max scaling",
            "Standardization using Z-score",
            "Categorical one-hot encoding",
            "Rename column",
            "Change column data type",
        ],
    )

    if transform_action in {"Normalization using Min-Max scaling", "Standardization using Z-score"}:
        transform_cols = st.multiselect("Select numerical columns", options=numeric_cols)
    elif transform_action == "Categorical one-hot encoding":
        transform_cols = st.multiselect("Select categorical columns", options=categorical_cols)
    else:
        transform_cols = []

    rename_source = st.selectbox("Column to rename", options=cleaned_df.columns.tolist(), key="rename_source")
    rename_target = st.text_input("New column name", key="rename_target")

    dtype_column = st.selectbox("Column for dtype change", options=cleaned_df.columns.tolist(), key="dtype_column")
    dtype_target = st.selectbox("Target dtype", options=["string", "integer", "float", "datetime", "category"], key="dtype_target")

    if st.button("Apply Transformation"):
        try:
            updated_df = cleaned_df.copy()
            if transform_action == "Normalization using Min-Max scaling":
                updated_df = min_max_scale(cleaned_df, transform_cols)
            elif transform_action == "Standardization using Z-score":
                updated_df = z_score_standardize(cleaned_df, transform_cols)
            elif transform_action == "Categorical one-hot encoding":
                updated_df = one_hot_encode(cleaned_df, transform_cols)
            elif transform_action == "Rename column":
                updated_df = rename_column(cleaned_df, rename_source, rename_target)
            elif transform_action == "Change column data type":
                updated_df = change_column_dtype(cleaned_df, dtype_column, dtype_target)
            apply_update(updated_df, f"Applied transformation: {transform_action}.")
            st.rerun()
        except Exception as exc:
            render_exception("Transformation failed", exc)

with tabs[4]:
    column_action = st.radio("Column management", options=["Drop selected columns", "Keep only selected columns"], horizontal=True)
    chosen_columns = st.multiselect("Select columns", options=cleaned_df.columns.tolist())
    if st.button("Apply Column Selection"):
        try:
            updated_df = drop_selected_columns(cleaned_df, chosen_columns) if column_action == "Drop selected columns" else keep_only_columns(cleaned_df, chosen_columns)
            apply_update(updated_df, f"Applied column selection: {column_action}.")
            st.rerun()
        except Exception as exc:
            render_exception("Column selection failed", exc)

with tabs[5]:
    filter_column = st.selectbox("Filter column", options=cleaned_df.columns.tolist())
    query_value = st.text_input("Search value for text columns")
    min_value = max_value = None
    if filter_column in numeric_cols:
        min_value = st.number_input("Minimum value", value=float(cleaned_df[filter_column].min()))
        max_value = st.number_input("Maximum value", value=float(cleaned_df[filter_column].max()))
    sort_column = st.selectbox("Sort column", options=cleaned_df.columns.tolist())
    ascending = st.toggle("Sort ascending", value=True)

    if st.button("Apply Filter and Sort"):
        try:
            filtered_df = filter_rows(cleaned_df, filter_column, query=query_value, min_value=min_value, max_value=max_value)
            updated_df = sort_rows(filtered_df, sort_column, ascending=ascending)
            apply_update(updated_df, f"Filtered rows on {filter_column} and sorted by {sort_column} ({'ascending' if ascending else 'descending'}).")
            st.rerun()
        except Exception as exc:
            render_exception("Filtering or sorting failed", exc)

with tabs[6]:
    st.markdown("### Processing History")
    if not st.session_state.processing_history:
        render_empty_state("No preprocessing steps have been recorded yet.")
    else:
        for index, step in enumerate(st.session_state.processing_history, start=1):
            st.write(f"{index}. {step}")
