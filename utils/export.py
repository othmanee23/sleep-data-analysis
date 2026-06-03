from __future__ import annotations

from datetime import datetime
from io import BytesIO
from pathlib import Path

import pandas as pd

from utils.statistics import correlation_matrix, descriptive_statistics, missing_values_summary, strongest_correlations, summary_text


ROOT_DIR = Path(__file__).resolve().parent.parent
EXPORT_DIR = ROOT_DIR / "exports"


def dataframe_to_csv_bytes(dataframe: pd.DataFrame) -> bytes:
    return dataframe.to_csv(index=False).encode("utf-8")


def dataframe_to_excel_bytes(dataframe: pd.DataFrame) -> bytes:
    output = BytesIO()
    with pd.ExcelWriter(output, engine="openpyxl") as writer:
        dataframe.to_excel(writer, sheet_name="Cleaned Data", index=False)
    output.seek(0)
    return output.read()


def statistics_to_csv_bytes(dataframe: pd.DataFrame) -> bytes:
    stats_df = descriptive_statistics(dataframe)
    return stats_df.to_csv().encode("utf-8")


def text_to_bytes(text: str) -> bytes:
    return text.encode("utf-8")


def dataframe_to_markdown_table(dataframe: pd.DataFrame, include_index: bool = False) -> str:
    if dataframe.empty:
        return "No data available."

    table_df = dataframe.copy()
    if include_index:
        table_df = table_df.reset_index()

    headers = [str(column) for column in table_df.columns]
    separator = ["---"] * len(headers)
    rows = ["| " + " | ".join(headers) + " |", "| " + " | ".join(separator) + " |"]

    for _, row in table_df.iterrows():
        values = ["-" if pd.isna(value) else str(value) for value in row.tolist()]
        rows.append("| " + " | ".join(values) + " |")
    return "\n".join(rows)


def build_markdown_report(original_df: pd.DataFrame, cleaned_df: pd.DataFrame, history: list[str]) -> str:
    cleaned_corr = correlation_matrix(cleaned_df)
    corr_insights = strongest_correlations(cleaned_corr)
    missing_summary = missing_values_summary(cleaned_df)
    stats_df = descriptive_statistics(cleaned_df)

    report_lines = [
        "# Sleep Data Analysis Report",
        "",
        f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
        "",
        "## Dataset Dimensions",
        f"- Original dataset: {summary_text(original_df)}",
        f"- Cleaned dataset: {summary_text(cleaned_df)}",
        "",
        "## Missing Values Summary",
        dataframe_to_markdown_table(missing_summary, include_index=False),
        "",
        "## Duplicate Summary",
        f"- Duplicate rows in cleaned dataset: {int(cleaned_df.duplicated().sum())}",
        "",
        "## Numerical Statistics",
        dataframe_to_markdown_table(stats_df, include_index=True) if not stats_df.empty else "No numeric columns available.",
        "",
        "## Correlation Insights",
        f"- Strongest positive correlations: {corr_insights['positive'] if corr_insights['positive'] else 'Not available'}",
        f"- Strongest negative correlations: {corr_insights['negative'] if corr_insights['negative'] else 'Not available'}",
        "",
        "## Preprocessing History",
    ]

    if history:
        report_lines.extend([f"- {step}" for step in history])
    else:
        report_lines.append("- No preprocessing steps were recorded.")

    report_lines.extend(
        [
            "",
            "## Main Observations About Sleep Data",
            "- Sleep indicators should be interpreted as analytical variables, not diagnostic evidence.",
            "- Missing values, duplicate rows, and outliers can materially change descriptive summaries.",
            "- Relationships between stress, activity, and sleep measures should be reviewed in context.",
        ]
    )
    return "\n".join(report_lines)


def build_academic_project_report(original_df: pd.DataFrame, cleaned_df: pd.DataFrame, history: list[str]) -> str:
    stats_df = descriptive_statistics(cleaned_df)
    missing_summary = missing_values_summary(cleaned_df)
    corr_df = correlation_matrix(cleaned_df)
    corr_insights = strongest_correlations(corr_df)

    return "\n".join(
        [
            "# Rapport Academique - Sciences de Donnees Medicales par Python",
            "",
            "## Sujet Selectionne",
            "Sujet 13: Analyse des donnees de sommeil (Sleep Health Dataset).",
            "",
            "## Objectif de l'Application",
            "Developper une application web interactive avec Python et Streamlit pour importer, explorer, nettoyer, pretraiter, visualiser et exporter des donnees medicales ou biomedicales liees au sommeil.",
            "",
            "## Technologies Utilisees",
            "- Python",
            "- Streamlit",
            "- Pandas",
            "- NumPy",
            "- Matplotlib",
            "- Plotly",
            "- OpenPyXL",
            "",
            "## Architecture",
            "- `app.py`: point d'entree principal et contexte general de l'application.",
            "- `pages/`: pages Streamlit organisees par workflow academique.",
            "- `utils/data_loader.py`: chargement CSV, dataset exemple, et session state.",
            "- `utils/preprocessing.py`: nettoyage, valeurs manquantes, doublons, outliers, transformations, filtrage.",
            "- `utils/statistics.py`: statistiques descriptives, valeurs manquantes, doublons, correlations.",
            "- `utils/visualization.py`: graphiques Plotly et Matplotlib reutilisables.",
            "- `utils/export.py`: generation CSV, Excel, rapports Markdown, et fichiers d'export.",
            "- `utils/error_handler.py`: messages, validation, styles, et etats vides.",
            "",
            "## Workflow Utilisateur",
            "1. Accueil et lecture du contexte academique.",
            "2. Importation CSV, chargement du dataset exemple, ou saisie via formulaire tabulaire.",
            "3. Analyse exploratoire: statistiques, distributions, correlations, valeurs manquantes, doublons.",
            "4. Preprocessing: nettoyage, transformations, selection de colonnes, filtrage et tri.",
            "5. Visualisation interactive: histogrammes, boxplots, heatmaps, scatter plots, bar charts, pie charts et series temporelles.",
            "6. Exportation: dataset nettoye, statistiques, rapport analytique, rapport academique et graphiques.",
            "",
            "## Dimensions du Dataset",
            f"- Dataset original: {summary_text(original_df)}",
            f"- Dataset nettoye: {summary_text(cleaned_df)}",
            "",
            "## Preprocessing Disponible",
            "- Suppression ou remplacement des valeurs manquantes par moyenne, mediane, mode ou valeur personnalisee.",
            "- Suppression des doublons.",
            "- Detection et suppression des outliers avec la methode IQR.",
            "- Normalisation Min-Max et standardisation Z-score.",
            "- Encodage one-hot des variables categorielles.",
            "- Renommage des colonnes et changement des types.",
            "- Selection, filtrage, recherche et tri des donnees.",
            "",
            "## Analyse Statistique",
            dataframe_to_markdown_table(stats_df, include_index=True) if not stats_df.empty else "Aucune colonne numerique disponible.",
            "",
            "## Valeurs Manquantes",
            dataframe_to_markdown_table(missing_summary, include_index=False),
            "",
            "## Analyse des Correlations",
            f"- Plus fortes correlations positives: {corr_insights['positive'] if corr_insights['positive'] else 'Non disponible'}",
            f"- Plus fortes correlations negatives: {corr_insights['negative'] if corr_insights['negative'] else 'Non disponible'}",
            "",
            "## Historique des Traitements",
            "\n".join(f"- {step}" for step in history) if history else "- Aucun traitement enregistre.",
            "",
            "## Captures d'Ecran Commentees",
            "- Accueil: presenter le contexte, les objectifs, le workflow et les KPI.",
            "- Importation: montrer le chargement CSV, le dataset exemple et le formulaire tabulaire.",
            "- Analyse exploratoire: montrer les statistiques, heatmaps, distributions, valeurs manquantes et doublons.",
            "- Preprocessing: montrer la comparaison avant/apres et l'historique des traitements.",
            "- Visualisations: montrer le dashboard interactif et la generation de graphiques.",
            "- Exportation: montrer les boutons de telechargement et les fichiers generes automatiquement.",
            "",
            "## Limites",
            "- Le projet est descriptif et analytique uniquement.",
            "- Aucune prediction, classification medicale ou recommandation clinique n'est fournie.",
            "- L'analyse d'images biomedicales mentionnee dans le sujet general n'est pas integree car le sujet selectionne est le dataset tabulaire de sommeil.",
            "",
            "## Ameliorations Futures",
            "- Ajouter un dictionnaire de donnees biomedicales plus complet.",
            "- Ajouter des templates de rapport parametrables.",
            "- Ajouter des captures d'ecran finales dans `assets/` pour le rendu du rapport.",
            "- Presenter les modeles predictifs uniquement comme travail futur, sans diagnostic medical.",
        ]
    )


def build_video_demo_script() -> str:
    return "\n".join(
        [
            "# Script de Demonstration Video - 5 Minutes",
            "",
            "## 0:00 - 0:30 | Introduction",
            "Presenter le titre: Medical Data Science with Python: Sleep Data Analysis. Preciser que le sujet correspond a l'analyse des donnees de sommeil et que l'objectif est academique.",
            "",
            "## 0:30 - 1:15 | Interface Complete",
            "Montrer la sidebar, les pages organisees, le mode sombre, les KPI cards, les tableaux interactifs et le workflow global.",
            "",
            "## 1:15 - 2:00 | Chargement des Donnees",
            "Charger le dataset exemple ou importer un CSV. Montrer les dimensions, types de colonnes, colonnes numeriques/categorielles, doublons, memoire et statistiques descriptives.",
            "",
            "## 2:00 - 2:30 | Formulaire des Donnees Tabulaires",
            "Ajouter une ligne via le formulaire manuel de donnees de sommeil. Montrer que la ligne est sauvegardee dans le dataset actif.",
            "",
            "## 2:30 - 3:20 | Analyse Exploratoire",
            "Montrer les statistiques, la matrice de correlation, la heatmap, les distributions, les valeurs manquantes et les doublons.",
            "",
            "## 3:20 - 4:10 | Preprocessing",
            "Appliquer une operation de nettoyage: remplacement des valeurs manquantes, suppression des doublons ou traitement des outliers. Montrer la comparaison avant/apres et l'historique.",
            "",
            "## 4:10 - 4:45 | Dashboard Interactif",
            "Montrer les visualisations du sommeil: duree de sommeil, qualite par occupation, stress vs qualite, activite physique, heart rate, daily steps, sleep disorder, heatmap et chart builder.",
            "",
            "## 4:45 - 5:00 | Exportation et Conclusion",
            "Exporter le dataset nettoye, Excel, statistiques, rapport analytique, rapport academique et graphiques. Conclure que le projet est analytique et non diagnostique.",
            "",
            "## Note sur les Images Biomedicales",
            "Le cahier des charges general mentionne l'analyse d'images biomedicales dans la video. Pour ce sujet selectionne, l'application reste volontairement centree sur le dataset tabulaire Sleep Health afin de respecter le theme et d'eviter toute interpretation diagnostique.",
        ]
    )


def build_export_bundle(original_df: pd.DataFrame, cleaned_df: pd.DataFrame, history: list[str], charts: list[dict] | None = None) -> dict[str, bytes]:
    charts = charts or []
    bundle = {
        "cleaned_sleep_data.csv": dataframe_to_csv_bytes(cleaned_df),
        "cleaned_sleep_data.xlsx": dataframe_to_excel_bytes(cleaned_df),
        "descriptive_statistics.csv": statistics_to_csv_bytes(cleaned_df),
        "sleep_analysis_report.md": text_to_bytes(build_markdown_report(original_df, cleaned_df, history)),
        "academic_project_report.md": text_to_bytes(build_academic_project_report(original_df, cleaned_df, history)),
        "video_demo_script.md": text_to_bytes(build_video_demo_script()),
    }

    for chart in charts:
        png_bytes = chart.get("png_bytes")
        if png_bytes:
            filename = f"{chart['name'].lower().replace(' ', '_')}.png"
            bundle[filename] = png_bytes
    return bundle


def save_export_bundle(bundle: dict[str, bytes]) -> list[Path]:
    EXPORT_DIR.mkdir(parents=True, exist_ok=True)
    written_files = []
    for filename, content in bundle.items():
        target = EXPORT_DIR / filename
        target.write_bytes(content)
        written_files.append(target)
    return written_files
