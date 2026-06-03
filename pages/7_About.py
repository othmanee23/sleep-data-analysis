from __future__ import annotations

import streamlit as st

from utils.data_loader import ensure_session_state
from utils.error_handler import inject_app_css, render_academic_sidebar, render_page_header


st.set_page_config(page_title="About | Sleep Data Analysis", layout="wide")
ensure_session_state()
inject_app_css()
render_academic_sidebar()

render_page_header(
    "About",
    "Project background, technology stack, limitations, and future directions for the sleep data analysis platform.",
)

left, right = st.columns([1.1, 1])

with left:
    st.markdown("### Project Description")
    st.markdown(
        """
        This application was built as an academic data analysis platform focused on sleep-related biomedical datasets.
        It supports exploratory analysis, data quality assessment, preprocessing, visualization, and export of analytical outputs.
        """
    )

    st.markdown("### Technologies Used")
    st.markdown(
        """
        - Python
        - Streamlit
        - Pandas
        - NumPy
        - Matplotlib
        - Plotly
        - OpenPyXL
        """
    )

    st.markdown("### Academic Objective")
    st.markdown(
        """
        The project demonstrates how medical data science workflows can be organized into a reusable analytical platform.
        The emphasis is on data understanding, preprocessing discipline, and presentation-ready outputs.
        """
    )

    st.markdown("### Project Rubric")
    st.markdown(
        """
        - Academic level: 2eme annee Licence Informatique Decisionnelle en Sante Digitale
        - Project module: Sciences de Donnees Medicales par Python
        - Selected topic: Sujet 13, analyse des donnees de sommeil
        - Deliverables: Streamlit application, source code, README, academic report, demo video script, and exportable outputs
        """
    )

with right:
    st.markdown("### Dataset Explanation")
    st.markdown(
        """
        The sample dataset includes common sleep-analysis fields such as sleep duration, quality of sleep, stress level,
        physical activity level, heart rate, daily steps, BMI category, blood pressure, occupation, gender, age, and sleep disorder.
        """
    )

    st.markdown("### Limitations")
    st.markdown(
        """
        - No machine learning model is included.
        - Statistical outputs are descriptive rather than predictive.
        - Data quality and interpretation depend on the source dataset.
        - Chart PNG export depends on runtime support for static image conversion.
        - Biomedical image analysis is not included because the selected topic is a tabular sleep-health dataset.
        """
    )

    st.markdown("### Future Improvements")
    st.markdown(
        """
        - Add richer biomedical metadata dictionaries
        - Add configurable report templates
        - Add automated data validation scoring
        - Add future-work sections for predictive analytics without embedding diagnosis claims
        """
    )

st.warning("This platform is intended for educational and analytical purposes only. It must not be used for medical diagnosis.")
