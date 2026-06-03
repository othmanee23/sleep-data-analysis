# Rapport Academique - Sciences de Donnees Medicales par Python

## Sujet Selectionne
Sujet 13: Analyse des donnees de sommeil (Sleep Health Dataset).

## Objectif de l'Application
Developper une application web interactive avec Python et Streamlit pour importer, explorer, nettoyer, pretraiter, visualiser et exporter des donnees medicales ou biomedicales liees au sommeil.

## Technologies Utilisees
- Python
- Streamlit
- Pandas
- NumPy
- Matplotlib
- Plotly
- OpenPyXL

## Architecture
- `app.py`: point d'entree principal et contexte general de l'application.
- `pages/`: pages Streamlit organisees par workflow academique.
- `utils/data_loader.py`: chargement CSV, dataset exemple, et session state.
- `utils/preprocessing.py`: nettoyage, valeurs manquantes, doublons, outliers, transformations, filtrage.
- `utils/statistics.py`: statistiques descriptives, valeurs manquantes, doublons, correlations.
- `utils/visualization.py`: graphiques Plotly et Matplotlib reutilisables.
- `utils/export.py`: generation CSV, Excel, rapports Markdown, et fichiers d'export.
- `utils/error_handler.py`: messages, validation, styles, et etats vides.

## Workflow Utilisateur
1. Accueil et lecture du contexte academique.
2. Importation CSV, chargement du dataset exemple, ou saisie via formulaire tabulaire.
3. Analyse exploratoire: statistiques, distributions, correlations, valeurs manquantes, doublons.
4. Preprocessing: nettoyage, transformations, selection de colonnes, filtrage et tri.
5. Visualisation interactive: histogrammes, boxplots, heatmaps, scatter plots, bar charts, pie charts et series temporelles.
6. Exportation: dataset nettoye, statistiques, rapport analytique, rapport academique et graphiques.

## Dimensions du Dataset
- Dataset original: 30 rows, 12 columns, 19 missing values, 1 duplicate rows.
- Dataset nettoye: 30 rows, 12 columns, 19 missing values, 1 duplicate rows.

## Preprocessing Disponible
- Suppression ou remplacement des valeurs manquantes par moyenne, mediane, mode ou valeur personnalisee.
- Suppression des doublons.
- Detection et suppression des outliers avec la methode IQR.
- Normalisation Min-Max et standardisation Z-score.
- Encodage one-hot des variables categorielles.
- Renommage des colonnes et changement des types.
- Selection, filtrage, recherche et tri des donnees.

## Analyse Statistique
| index | mean | median | mode | variance | std_dev | min | q1 | q2 | q3 | max |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Age | 36.233 | 35.5 | 27.0 | 57.013 | 7.551 | 24.0 | 30.25 | 35.5 | 41.75 | 52.0 |
| Sleep Duration | 6.387 | 6.35 | 5.7 | 0.369 | 0.608 | 5.4 | 5.9 | 6.35 | 6.875 | 7.5 |
| Quality of Sleep | 6.207 | 6.0 | 5.0 | 1.884 | 1.373 | 4.0 | 5.0 | 6.0 | 7.0 | 8.0 |
| Stress Level | 6.667 | 7.0 | 8.0 | 2.506 | 1.583 | 4.0 | 5.25 | 7.0 | 8.0 | 9.0 |
| Physical Activity Level | 37.0 | 35.5 | 30.0 | 250.276 | 15.82 | 12.0 | 24.25 | 35.5 | 49.5 | 65.0 |
| Heart Rate | 77.586 | 76.0 | 69.0 | 55.037 | 7.419 | 67.0 | 72.0 | 76.0 | 84.0 | 91.0 |
| Daily Steps | 7056.667 | 7100.0 | 6400.0 | 5320471.264 | 2306.615 | 3200.0 | 5050.0 | 7100.0 | 8625.0 | 12000.0 |

## Valeurs Manquantes
| column | missing_count | missing_percentage |
| --- | --- | --- |
| Sleep Disorder | 16 | 53.33 |
| Quality of Sleep | 1 | 3.33 |
| Heart Rate | 1 | 3.33 |
| BMI Category | 1 | 3.33 |
| Age | 0 | 0.0 |
| Gender | 0 | 0.0 |
| Occupation | 0 | 0.0 |
| Sleep Duration | 0 | 0.0 |
| Stress Level | 0 | 0.0 |
| Physical Activity Level | 0 | 0.0 |
| Daily Steps | 0 | 0.0 |
| Blood Pressure | 0 | 0.0 |

## Analyse des Correlations
- Plus fortes correlations positives: [('Physical Activity Level vs Physical Activity Level', nan), ('Heart Rate vs Heart Rate', nan), ('Daily Steps vs Daily Steps', nan)]
- Plus fortes correlations negatives: [('Heart Rate vs Quality of Sleep', -0.969), ('Physical Activity Level vs Stress Level', -0.969), ('Stress Level vs Physical Activity Level', -0.969)]

## Historique des Traitements
- Loaded dataset: sample_sleep_data.csv

## Captures d'Ecran Commentees
- Accueil: presenter le contexte, les objectifs, le workflow et les KPI.
- Importation: montrer le chargement CSV, le dataset exemple et le formulaire tabulaire.
- Analyse exploratoire: montrer les statistiques, heatmaps, distributions, valeurs manquantes et doublons.
- Preprocessing: montrer la comparaison avant/apres et l'historique des traitements.
- Visualisations: montrer le dashboard interactif et la generation de graphiques.
- Exportation: montrer les boutons de telechargement et les fichiers generes automatiquement.

## Limites
- Le projet est descriptif et analytique uniquement.
- Aucune prediction, classification medicale ou recommandation clinique n'est fournie.
- L'analyse d'images biomedicales mentionnee dans le sujet general n'est pas integree car le sujet selectionne est le dataset tabulaire de sommeil.

## Ameliorations Futures
- Ajouter un dictionnaire de donnees biomedicales plus complet.
- Ajouter des templates de rapport parametrables.
- Ajouter des captures d'ecran finales dans `assets/` pour le rendu du rapport.
- Presenter les modeles predictifs uniquement comme travail futur, sans diagnostic medical.