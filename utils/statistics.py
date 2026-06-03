from __future__ import annotations

import numpy as np
import pandas as pd


def dataset_overview(dataframe: pd.DataFrame) -> dict[str, int | float]:
    numeric_cols = dataframe.select_dtypes(include="number").columns
    categorical_cols = dataframe.select_dtypes(exclude="number").columns
    memory_usage_mb = dataframe.memory_usage(deep=True).sum() / (1024 * 1024)
    return {
        "rows": int(dataframe.shape[0]),
        "columns": int(dataframe.shape[1]),
        "numeric_columns": int(len(numeric_cols)),
        "categorical_columns": int(len(categorical_cols)),
        "missing_values": int(dataframe.isna().sum().sum()),
        "duplicate_rows": int(dataframe.duplicated().sum()),
        "memory_usage_mb": round(memory_usage_mb, 3),
    }


def column_type_summary(dataframe: pd.DataFrame) -> pd.DataFrame:
    return pd.DataFrame(
        {
            "column": dataframe.columns,
            "dtype": dataframe.dtypes.astype(str).values,
            "non_null_count": dataframe.notna().sum().values,
        }
    )


def descriptive_statistics(dataframe: pd.DataFrame) -> pd.DataFrame:
    numeric_df = dataframe.select_dtypes(include="number")
    if numeric_df.empty:
        return pd.DataFrame()

    mode_series = numeric_df.mode(dropna=True)
    mode_values = mode_series.iloc[0] if not mode_series.empty else pd.Series(index=numeric_df.columns, dtype=float)

    stats = pd.DataFrame(
        {
            "mean": numeric_df.mean(),
            "median": numeric_df.median(),
            "mode": mode_values.reindex(numeric_df.columns),
            "variance": numeric_df.var(),
            "std_dev": numeric_df.std(),
            "min": numeric_df.min(),
            "q1": numeric_df.quantile(0.25),
            "q2": numeric_df.quantile(0.50),
            "q3": numeric_df.quantile(0.75),
            "max": numeric_df.max(),
        }
    )
    return stats.round(3)


def categorical_summary(dataframe: pd.DataFrame) -> pd.DataFrame:
    categorical_df = dataframe.select_dtypes(exclude="number")
    if categorical_df.empty:
        return pd.DataFrame()

    rows = []
    for column in categorical_df.columns:
        top_values = categorical_df[column].value_counts(dropna=False).head(5).to_dict()
        rows.append(
            {
                "column": column,
                "unique_values": categorical_df[column].nunique(dropna=True),
                "most_common": categorical_df[column].mode(dropna=True).iloc[0] if not categorical_df[column].mode(dropna=True).empty else None,
                "top_values": ", ".join(f"{key}: {value}" for key, value in top_values.items()),
            }
        )
    return pd.DataFrame(rows)


def missing_values_summary(dataframe: pd.DataFrame) -> pd.DataFrame:
    missing_count = dataframe.isna().sum()
    summary = pd.DataFrame(
        {
            "column": missing_count.index,
            "missing_count": missing_count.values,
            "missing_percentage": ((missing_count.values / len(dataframe)) * 100).round(2) if len(dataframe) else 0,
        }
    )
    return summary.sort_values(by="missing_count", ascending=False).reset_index(drop=True)


def duplicate_rows(dataframe: pd.DataFrame) -> pd.DataFrame:
    return dataframe[dataframe.duplicated(keep=False)].copy()


def correlation_matrix(dataframe: pd.DataFrame) -> pd.DataFrame:
    numeric_df = dataframe.select_dtypes(include="number")
    if numeric_df.shape[1] < 2:
        return pd.DataFrame()
    return numeric_df.corr(numeric_only=True).round(3)


def strongest_correlations(correlation_df: pd.DataFrame, top_n: int = 3) -> dict[str, list[tuple[str, float]]]:
    if correlation_df.empty:
        return {"positive": [], "negative": []}

    stacked = correlation_df.where(~np.eye(correlation_df.shape[0], dtype=bool)).stack().sort_values()
    if stacked.empty:
        return {"positive": [], "negative": []}

    strongest_negative = stacked.head(top_n)
    strongest_positive = stacked.tail(top_n).sort_values(ascending=False)

    return {
        "positive": [(f"{idx[0]} vs {idx[1]}", round(value, 3)) for idx, value in strongest_positive.items()],
        "negative": [(f"{idx[0]} vs {idx[1]}", round(value, 3)) for idx, value in strongest_negative.items()],
    }


def summary_text(dataframe: pd.DataFrame) -> str:
    overview = dataset_overview(dataframe)
    return (
        f"{overview['rows']} rows, {overview['columns']} columns, "
        f"{overview['missing_values']} missing values, {overview['duplicate_rows']} duplicate rows."
    )
