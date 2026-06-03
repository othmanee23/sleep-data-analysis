from __future__ import annotations

import os
import tempfile

from pathlib import Path

runtime_cache_root = Path(tempfile.gettempdir()) / "pyttt-runtime-cache"
runtime_cache_root.mkdir(parents=True, exist_ok=True)

matplotlib_cache_dir = runtime_cache_root / "matplotlib"
fontconfig_cache_dir = runtime_cache_root / "fontconfig"
matplotlib_cache_dir.mkdir(parents=True, exist_ok=True)
fontconfig_cache_dir.mkdir(parents=True, exist_ok=True)

os.environ.setdefault("MPLCONFIGDIR", str(matplotlib_cache_dir))
os.environ.setdefault("XDG_CACHE_HOME", str(fontconfig_cache_dir))

import matplotlib.pyplot as plt
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots


PLOTLY_TEMPLATE = "plotly_dark"


def create_histogram(dataframe: pd.DataFrame, column: str, color: str | None = None, title: str | None = None):
    return px.histogram(
        dataframe,
        x=column,
        color=color,
        template=PLOTLY_TEMPLATE,
        nbins=20,
        opacity=0.85,
        title=title or f"Distribution of {column}",
    )


def create_density_plot(dataframe: pd.DataFrame, column: str, color: str | None = None, title: str | None = None):
    return px.histogram(
        dataframe,
        x=column,
        color=color,
        histnorm="probability density",
        marginal="box",
        template=PLOTLY_TEMPLATE,
        opacity=0.75,
        title=title or f"Density-style Distribution of {column}",
    )


def create_boxplot(dataframe: pd.DataFrame, x: str | None, y: str, color: str | None = None, title: str | None = None):
    return px.box(
        dataframe,
        x=x,
        y=y,
        color=color,
        points="outliers",
        template=PLOTLY_TEMPLATE,
        title=title or f"Boxplot of {y}",
    )


def create_scatter(dataframe: pd.DataFrame, x: str, y: str, color: str | None = None, title: str | None = None):
    return px.scatter(
        dataframe,
        x=x,
        y=y,
        color=color,
        template=PLOTLY_TEMPLATE,
        title=title or f"{y} vs {x}",
        trendline=None,
    )


def create_line_chart(dataframe: pd.DataFrame, x: str, y: str, color: str | None = None, title: str | None = None):
    plot_df = dataframe.copy()
    if x in plot_df.columns:
        parsed_x = pd.to_datetime(plot_df[x], errors="coerce")
        if parsed_x.notna().any():
            plot_df[x] = parsed_x
            plot_df = plot_df.sort_values(by=x)
    return px.line(
        plot_df,
        x=x,
        y=y,
        color=color,
        markers=True,
        template=PLOTLY_TEMPLATE,
        title=title or f"{y} over {x}",
    )


def create_bar_chart(dataframe: pd.DataFrame, x: str, y: str | None = None, color: str | None = None, title: str | None = None):
    plot_df = dataframe.copy()
    if y and y in plot_df.columns:
        plot_df = plot_df.groupby(x, dropna=False)[y].mean(numeric_only=True).reset_index()
    return px.bar(
        plot_df,
        x=x,
        y=y,
        color=color if color in plot_df.columns else None,
        template=PLOTLY_TEMPLATE,
        title=title or f"Bar Chart for {x}",
    )


def create_pie_chart(dataframe: pd.DataFrame, column: str, title: str | None = None):
    counts = dataframe[column].fillna("Missing").value_counts().reset_index()
    counts.columns = [column, "count"]
    return px.pie(
        counts,
        names=column,
        values="count",
        template=PLOTLY_TEMPLATE,
        title=title or f"Distribution of {column}",
    )


def create_correlation_heatmap(correlation_df: pd.DataFrame, title: str = "Correlation Heatmap"):
    return px.imshow(
        correlation_df,
        text_auto=True,
        color_continuous_scale="RdBu_r",
        zmin=-1,
        zmax=1,
        template=PLOTLY_TEMPLATE,
        title=title,
    )


def create_missing_values_chart(missing_summary: pd.DataFrame):
    filtered = missing_summary[missing_summary["missing_count"] > 0]
    return px.bar(
        filtered,
        x="column",
        y="missing_count",
        color="missing_percentage",
        template=PLOTLY_TEMPLATE,
        title="Missing Values by Column",
    )


def create_before_after_boxplot(before_df: pd.DataFrame, after_df: pd.DataFrame, column: str):
    figure = make_subplots(rows=1, cols=2, subplot_titles=("Before", "After"))
    figure.add_trace(go.Box(y=before_df[column], name="Before", marker_color="#ef4444"), row=1, col=1)
    figure.add_trace(go.Box(y=after_df[column], name="After", marker_color="#22c55e"), row=1, col=2)
    figure.update_layout(template=PLOTLY_TEMPLATE, title=f"Outlier Comparison for {column}", showlegend=False)
    return figure


def create_matplotlib_distribution(dataframe: pd.DataFrame, column: str):
    fig, ax = plt.subplots(figsize=(6, 4))
    dataframe[column].dropna().plot(kind="hist", bins=20, ax=ax, color="#60a5fa", edgecolor="#0f172a")
    ax.set_title(f"Histogram of {column}")
    ax.set_xlabel(column)
    ax.set_ylabel("Frequency")
    fig.tight_layout()
    return fig


def export_plotly_png(figure) -> bytes | None:
    try:
        return figure.to_image(format="png")
    except Exception:
        return None
