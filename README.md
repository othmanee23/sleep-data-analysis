# Medical Data Science with Python: Sleep Data Analysis

An academic Streamlit application for importing, exploring, cleaning, preprocessing, visualizing, and exporting sleep-related datasets.

## Features

- CSV upload with validation and sample dataset loading
- Manual tabular sleep-record form for academic demonstration
- Exploratory data analysis for numerical and categorical variables
- Missing value, duplicate, outlier, scaling, encoding, filtering, and datatype workflows
- Interactive Plotly dashboard for sleep indicators, including comparative and time-series charts
- Export of cleaned datasets, descriptive statistics, academic reports, video script, and chart images when available
- Streamlit `session_state` support for dataset persistence, processing history, generated charts, and exports

## Technologies

- Python
- Streamlit
- Pandas
- NumPy
- Matplotlib
- Plotly
- OpenPyXL

## Installation

1. Create and activate a Python virtual environment.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the App

```bash
streamlit run app.py
```

## Project Structure

```text
project/
│── app.py
│── pages/
│   ├── 1_Home.py
│   ├── 2_Data_Import.py
│   ├── 3_Exploratory_Analysis.py
│   ├── 4_Preprocessing.py
│   ├── 5_Visualizations.py
│   ├── 6_Export.py
│   └── 7_About.py
│── utils/
│   ├── data_loader.py
│   ├── preprocessing.py
│   ├── statistics.py
│   ├── visualization.py
│   ├── export.py
│   └── error_handler.py
│── data/
│   └── sample_sleep_data.csv
│── exports/
│── assets/
│── docs/
│── requirements.txt
│── README.md
```

## Academic Context

This platform is designed for academic demonstrations of medical and biomedical data analysis workflows. It focuses on exploratory analysis, preprocessing, visualization, and export tasks for sleep-related datasets.

The selected project topic is **Sujet 13: Analyse des donnees de sommeil / Sleep Health Dataset** from the provided SDM project list. The project is analytical only and does not make medical diagnosis claims.

## Academic Deliverables

- `docs/academic_report.md`: static academic report template aligned with the PDF rubric
- `docs/video_demo_script.md`: 5-minute demonstration script
- `docs/evaluation_checklist.md`: requirement-by-requirement compliance checklist
- `exports/academic_project_report.md`: generated report from the active dataset
- `exports/video_demo_script.md`: generated video script from the app export page

## Screenshots

- `assets/home-page.png`
- `assets/import-page.png`
- `assets/eda-page.png`
- `assets/preprocessing-page.png`
- `assets/visualizations-page.png`
- `assets/export-page.png`

Add screenshots after running the app locally.

## Limitations

- No machine learning pipeline is included.
- Plotly PNG export depends on the runtime supporting static image conversion.
- Insights are descriptive only and should not be used for medical diagnosis.

## Future Improvements

- Add automated data quality scoring
- Add configurable report templates
- Add richer biomedical metadata dictionaries
- Add optional forecasting or machine learning as future work only
