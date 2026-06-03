from __future__ import annotations

from typing import Any

import numpy as np
import pandas as pd


def drop_rows_with_missing(dataframe: pd.DataFrame) -> pd.DataFrame:
    return dataframe.dropna().reset_index(drop=True)


def drop_columns_with_missing(dataframe: pd.DataFrame) -> pd.DataFrame:
    return dataframe.dropna(axis=1)


def fill_numeric_missing(dataframe: pd.DataFrame, columns: list[str], strategy: str = "mean", custom_value: Any = None) -> pd.DataFrame:
    updated = dataframe.copy()
    for column in columns:
        if column not in updated.columns or not pd.api.types.is_numeric_dtype(updated[column]):
            continue
        if strategy == "mean":
            fill_value = updated[column].mean()
        elif strategy == "median":
            fill_value = updated[column].median()
        elif strategy == "custom":
            fill_value = custom_value
        else:
            continue
        updated[column] = updated[column].fillna(fill_value)
    return updated


def fill_categorical_missing(dataframe: pd.DataFrame, columns: list[str], strategy: str = "mode", custom_value: Any = None) -> pd.DataFrame:
    updated = dataframe.copy()
    for column in columns:
        if column not in updated.columns:
            continue
        if strategy == "mode":
            mode_series = updated[column].mode(dropna=True)
            fill_value = mode_series.iloc[0] if not mode_series.empty else "Unknown"
        else:
            fill_value = custom_value
        updated[column] = updated[column].fillna(fill_value)
    return updated


def remove_duplicates(dataframe: pd.DataFrame) -> pd.DataFrame:
    return dataframe.drop_duplicates().reset_index(drop=True)


def detect_outliers_iqr(dataframe: pd.DataFrame, columns: list[str]) -> pd.DataFrame:
    rows = []
    for column in columns:
        if column not in dataframe.columns or not pd.api.types.is_numeric_dtype(dataframe[column]):
            continue
        series = dataframe[column].dropna()
        if series.empty:
            continue
        q1 = series.quantile(0.25)
        q3 = series.quantile(0.75)
        iqr = q3 - q1
        lower = q1 - 1.5 * iqr
        upper = q3 + 1.5 * iqr
        mask = (dataframe[column] < lower) | (dataframe[column] > upper)
        rows.append(
            {
                "column": column,
                "lower_bound": round(lower, 3),
                "upper_bound": round(upper, 3),
                "outlier_count": int(mask.sum()),
            }
        )
    return pd.DataFrame(rows)


def remove_outliers_iqr(dataframe: pd.DataFrame, columns: list[str]) -> pd.DataFrame:
    updated = dataframe.copy()
    for column in columns:
        if column not in updated.columns or not pd.api.types.is_numeric_dtype(updated[column]):
            continue
        q1 = updated[column].quantile(0.25)
        q3 = updated[column].quantile(0.75)
        iqr = q3 - q1
        lower = q1 - 1.5 * iqr
        upper = q3 + 1.5 * iqr
        updated = updated[(updated[column].isna()) | ((updated[column] >= lower) & (updated[column] <= upper))]
    return updated.reset_index(drop=True)


def min_max_scale(dataframe: pd.DataFrame, columns: list[str]) -> pd.DataFrame:
    updated = dataframe.copy()
    for column in columns:
        if column not in updated.columns or not pd.api.types.is_numeric_dtype(updated[column]):
            continue
        col_min = updated[column].min()
        col_max = updated[column].max()
        if pd.isna(col_min) or pd.isna(col_max) or col_min == col_max:
            continue
        updated[column] = (updated[column] - col_min) / (col_max - col_min)
    return updated


def z_score_standardize(dataframe: pd.DataFrame, columns: list[str]) -> pd.DataFrame:
    updated = dataframe.copy()
    for column in columns:
        if column not in updated.columns or not pd.api.types.is_numeric_dtype(updated[column]):
            continue
        mean = updated[column].mean()
        std = updated[column].std()
        if pd.isna(std) or std == 0:
            continue
        updated[column] = (updated[column] - mean) / std
    return updated


def one_hot_encode(dataframe: pd.DataFrame, columns: list[str]) -> pd.DataFrame:
    valid_columns = [column for column in columns if column in dataframe.columns]
    if not valid_columns:
        return dataframe.copy()
    return pd.get_dummies(dataframe, columns=valid_columns, drop_first=False)


def rename_column(dataframe: pd.DataFrame, old_name: str, new_name: str) -> pd.DataFrame:
    if not old_name or not new_name or old_name not in dataframe.columns:
        return dataframe.copy()
    return dataframe.rename(columns={old_name: new_name})


def change_column_dtype(dataframe: pd.DataFrame, column: str, target_dtype: str) -> pd.DataFrame:
    updated = dataframe.copy()
    if column not in updated.columns:
        return updated

    if target_dtype == "string":
        updated[column] = updated[column].astype("string")
    elif target_dtype == "integer":
        updated[column] = pd.to_numeric(updated[column], errors="coerce").astype("Int64")
    elif target_dtype == "float":
        updated[column] = pd.to_numeric(updated[column], errors="coerce").astype(float)
    elif target_dtype == "datetime":
        updated[column] = pd.to_datetime(updated[column], errors="coerce")
    elif target_dtype == "category":
        updated[column] = updated[column].astype("category")
    return updated


def drop_selected_columns(dataframe: pd.DataFrame, columns: list[str]) -> pd.DataFrame:
    return dataframe.drop(columns=[column for column in columns if column in dataframe.columns], errors="ignore")


def keep_only_columns(dataframe: pd.DataFrame, columns: list[str]) -> pd.DataFrame:
    valid_columns = [column for column in columns if column in dataframe.columns]
    return dataframe[valid_columns].copy() if valid_columns else dataframe.copy()


def filter_rows(dataframe: pd.DataFrame, column: str, query: str | None = None, min_value: float | None = None, max_value: float | None = None) -> pd.DataFrame:
    updated = dataframe.copy()
    if column not in updated.columns:
        return updated

    series = updated[column]
    if pd.api.types.is_numeric_dtype(series):
        if min_value is not None:
            updated = updated[series >= min_value]
        if max_value is not None:
            updated = updated[series <= max_value]
    elif query:
        updated = updated[series.astype(str).str.contains(query, case=False, na=False)]
    return updated.reset_index(drop=True)


def sort_rows(dataframe: pd.DataFrame, column: str, ascending: bool = True) -> pd.DataFrame:
    if column not in dataframe.columns:
        return dataframe.copy()
    return dataframe.sort_values(by=column, ascending=ascending).reset_index(drop=True)


def compare_shapes(original_df: pd.DataFrame, cleaned_df: pd.DataFrame) -> dict[str, int]:
    return {
        "original_rows": int(original_df.shape[0]),
        "original_columns": int(original_df.shape[1]),
        "cleaned_rows": int(cleaned_df.shape[0]),
        "cleaned_columns": int(cleaned_df.shape[1]),
        "removed_rows": int(original_df.shape[0] - cleaned_df.shape[0]),
        "removed_columns": int(original_df.shape[1] - cleaned_df.shape[1]),
    }
