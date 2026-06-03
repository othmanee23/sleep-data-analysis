from __future__ import annotations

import pandas as pd
import streamlit as st


def inject_app_css() -> None:
    st.markdown(
        """
        <style>
        .block-container {
            padding-top: 1.5rem;
            padding-bottom: 2rem;
        }
        .hero-card, .info-card {
            border: 1px solid rgba(148, 163, 184, 0.18);
            background: linear-gradient(180deg, rgba(15, 23, 42, 0.95), rgba(15, 23, 42, 0.72));
            border-radius: 8px;
            padding: 1rem 1.1rem;
            margin-bottom: 0.75rem;
        }
        .hero-title {
            font-size: 1.6rem;
            font-weight: 700;
            margin-bottom: 0.35rem;
        }
        .muted-text {
            color: #cbd5e1;
            font-size: 0.95rem;
        }
        .small-label {
            color: #94a3b8;
            font-size: 0.82rem;
            text-transform: uppercase;
            letter-spacing: 0.04em;
        }
        .value-text {
            font-size: 1.4rem;
            font-weight: 700;
            margin: 0.15rem 0;
        }
        div[data-testid="stMetric"] {
            border: 1px solid rgba(148, 163, 184, 0.18);
            border-radius: 8px;
            padding: 0.75rem;
            background: rgba(15, 23, 42, 0.6);
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_page_header(title: str, description: str) -> None:
    st.markdown(
        f"""
        <div class="hero-card">
            <div class="hero-title">{title}</div>
            <div class="muted-text">{description}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_academic_sidebar() -> None:
    st.sidebar.markdown("### Navigation academique")
    links = [
        ("pages/1_Home.py", "Accueil"),
        ("pages/2_Data_Import.py", "Importation des donnees"),
        ("pages/3_Exploratory_Analysis.py", "Analyse exploratoire"),
        ("pages/4_Preprocessing.py", "Preprocessing"),
        ("pages/5_Visualizations.py", "Visualisations"),
        ("pages/6_Export.py", "Exportation"),
        ("pages/7_About.py", "A propos"),
    ]
    try:
        for page, label in links:
            st.sidebar.page_link(page, label=label)
    except Exception:
        for _, label in links:
            st.sidebar.markdown(f"- {label}")


def render_info_card(title: str, value: str, caption: str = "") -> None:
    card_html = f"""
    <div class="info-card">
        <div class="small-label">{title}</div>
        <div class="value-text">{value}</div>
        <div class="muted-text">{caption}</div>
    </div>
    """
    st.markdown(card_html, unsafe_allow_html=True)


def render_empty_state(message: str) -> None:
    st.info(message)


def validate_uploaded_file(uploaded_file) -> None:
    if uploaded_file is None:
        raise ValueError("Please upload a CSV file first.")
    if not uploaded_file.name.lower().endswith(".csv"):
        raise ValueError("Unsupported format. Please upload a CSV file.")


def validate_dataframe(dataframe: pd.DataFrame | None) -> None:
    if dataframe is None:
        raise ValueError("No dataset is available.")
    if dataframe.empty:
        raise ValueError("The dataset is empty.")


def render_exception(context: str, error: Exception) -> None:
    st.error(f"{context}: {error}")
