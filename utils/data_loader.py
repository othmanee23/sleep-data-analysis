from __future__ import annotations

from pathlib import Path
from typing import Any

import pandas as pd
import streamlit as st


ROOT_DIR = Path(__file__).resolve().parent.parent
SAMPLE_DATA_PATH = ROOT_DIR / "data" / "sample_sleep_data.csv"


def ensure_session_state() -> None:
    defaults: dict[str, Any] = {
        "original_dataset": None,
        "cleaned_dataset": None,
        "processing_history": [],
        "generated_charts": [],
        "export_files": {},
        "dataset_name": None,
        "chart_counter": 0,
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def load_sample_data() -> pd.DataFrame:
    return pd.read_csv(SAMPLE_DATA_PATH)


def load_uploaded_csv(uploaded_file: Any) -> pd.DataFrame:
    encodings = ("utf-8", "utf-8-sig", "latin-1", "cp1252")
    file_bytes = uploaded_file.getvalue()

    if not file_bytes:
        raise ValueError("The uploaded file is empty.")

    for encoding in encodings:
        try:
            dataframe = pd.read_csv(uploaded_file, encoding=encoding)
            if dataframe.empty and len(dataframe.columns) == 0:
                raise ValueError("The uploaded file does not contain tabular data.")
            uploaded_file.seek(0)
            return dataframe
        except UnicodeDecodeError:
            uploaded_file.seek(0)
            continue
        except pd.errors.EmptyDataError as exc:
            raise ValueError("The uploaded file is empty.") from exc
        except pd.errors.ParserError as exc:
            raise ValueError("The CSV file could not be parsed. Check the delimiter and format.") from exc

    raise ValueError("The file could not be decoded. Try saving it as UTF-8 CSV.")


def set_active_dataset(dataframe: pd.DataFrame, dataset_name: str) -> None:
    st.session_state.original_dataset = dataframe.copy()
    st.session_state.cleaned_dataset = dataframe.copy()
    st.session_state.dataset_name = dataset_name
    st.session_state.processing_history = [f"Loaded dataset: {dataset_name}"]
    st.session_state.generated_charts = []
    st.session_state.export_files = {}


def get_original_dataset() -> pd.DataFrame | None:
    return st.session_state.get("original_dataset")


def get_cleaned_dataset() -> pd.DataFrame | None:
    return st.session_state.get("cleaned_dataset")


def update_cleaned_dataset(dataframe: pd.DataFrame) -> None:
    st.session_state.cleaned_dataset = dataframe.copy()


def append_record_to_active_dataset(record: dict[str, Any], dataset_name: str = "manual_sleep_records") -> None:
    new_row = pd.DataFrame([record])
    original = get_original_dataset()
    cleaned = get_cleaned_dataset()

    if original is None or cleaned is None:
        st.session_state.original_dataset = new_row.copy()
        st.session_state.cleaned_dataset = new_row.copy()
        st.session_state.dataset_name = dataset_name
        st.session_state.processing_history = [f"Created dataset from manual tabular form: {dataset_name}"]
        return

    st.session_state.original_dataset = pd.concat([original, new_row], ignore_index=True)
    st.session_state.cleaned_dataset = pd.concat([cleaned, new_row], ignore_index=True)
    add_processing_history("Added one row from the manual tabular sleep-data form.")


def get_working_dataset(prefer_cleaned: bool = True) -> pd.DataFrame | None:
    if prefer_cleaned and st.session_state.get("cleaned_dataset") is not None:
        return st.session_state.cleaned_dataset.copy()
    if st.session_state.get("original_dataset") is not None:
        return st.session_state.original_dataset.copy()
    return None


def reset_cleaned_dataset() -> None:
    original = get_original_dataset()
    if original is not None:
        st.session_state.cleaned_dataset = original.copy()
        add_processing_history("Reset cleaned dataset to the original imported dataset.")


def add_processing_history(step: str) -> None:
    history = st.session_state.get("processing_history", [])
    history.append(step)
    st.session_state.processing_history = history


def store_chart(chart_name: str, figure: Any, png_bytes: bytes | None = None) -> None:
    chart_counter = st.session_state.get("chart_counter", 0) + 1
    st.session_state.chart_counter = chart_counter
    chart_record = {
        "id": chart_counter,
        "name": chart_name,
        "figure": figure,
        "png_bytes": png_bytes,
    }
    charts = st.session_state.get("generated_charts", [])
    charts.append(chart_record)
    st.session_state.generated_charts = charts


def register_export_file(filename: str, content: bytes | str) -> None:
    export_files = st.session_state.get("export_files", {})
    export_files[filename] = content
    st.session_state.export_files = export_files


def numeric_columns(dataframe: pd.DataFrame) -> list[str]:
    return dataframe.select_dtypes(include="number").columns.tolist()


def categorical_columns(dataframe: pd.DataFrame) -> list[str]:
    return dataframe.select_dtypes(exclude="number").columns.tolist()
