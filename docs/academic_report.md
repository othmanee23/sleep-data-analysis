# Rapport Academique - Sciences de Donnees Medicales par Python

## Sujet

Sujet 13: Analyse des donnees de sommeil (Sleep Health Dataset).

## Objectif

Ce projet developpe une application web interactive avec Python et Streamlit pour importer, explorer, nettoyer, pretraiter, visualiser et exporter des donnees medicales ou biomedicales liees au sommeil.

Le projet reste volontairement descriptif et analytique. Il ne produit aucun diagnostic medical et n'integre aucun modele de machine learning.

## Technologies

- Python
- Streamlit
- Pandas
- NumPy
- Matplotlib
- Plotly
- OpenPyXL

## Architecture

```text
project/
|-- app.py
|-- pages/
|-- utils/
|-- data/
|-- exports/
|-- assets/
|-- docs/
|-- requirements.txt
`-- README.md
```

## Modules

- `utils/data_loader.py`: import CSV, dataset exemple, formulaire tabulaire et session state.
- `utils/preprocessing.py`: nettoyage, valeurs manquantes, doublons, outliers, transformations, filtrage et tri.
- `utils/statistics.py`: statistiques descriptives, valeurs manquantes, doublons et correlations.
- `utils/visualization.py`: graphiques Plotly et Matplotlib reutilisables.
- `utils/export.py`: generation CSV, Excel, rapports Markdown et fichiers d'export.
- `utils/error_handler.py`: validation, messages utilisateur, styles et etats vides.

## Workflow

1. Accueil et contexte academique.
2. Importation CSV, chargement du dataset exemple ou saisie par formulaire tabulaire.
3. Analyse exploratoire: statistiques, distributions, correlations, valeurs manquantes et doublons.
4. Preprocessing: nettoyage, transformations, selection, filtrage et tri.
5. Visualisations: histogrammes, boxplots, heatmaps, scatter plots, pie charts, bar charts et series temporelles.
6. Exportation: dataset nettoye, statistiques, rapports et graphiques.

## Preprocessing

L'application permet:

- suppression de lignes ou colonnes avec valeurs manquantes;
- remplacement par moyenne, mediane, mode ou valeur personnalisee;
- suppression des doublons;
- detection et suppression des outliers avec la methode IQR;
- visualisation avant/apres des outliers;
- normalisation Min-Max;
- standardisation Z-score;
- encodage one-hot des variables categorielles;
- renommage des colonnes;
- changement des types de donnees;
- selection, filtrage, recherche et tri.

## Analyse Statistique

L'application calcule:

- moyenne;
- mediane;
- mode;
- variance;
- ecart-type;
- minimum;
- maximum;
- quartiles;
- matrice de correlation;
- correlations positives et negatives les plus fortes.

## Captures d'Ecran Commentees

Ajouter les captures finales dans `assets/` apres execution de l'application:

- `assets/home-page.png`: contexte, objectifs, workflow et KPI.
- `assets/import-page.png`: chargement CSV, dataset exemple, formulaire tabulaire et profil du dataset.
- `assets/eda-page.png`: statistiques, correlations, distributions, valeurs manquantes et doublons.
- `assets/preprocessing-page.png`: comparaison avant/apres et historique des traitements.
- `assets/visualizations-page.png`: dashboard interactif et chart builder.
- `assets/export-page.png`: fichiers generes, rapports et boutons de telechargement.

## Limites

- Le projet ne fait pas de prediction.
- Le projet ne donne aucune recommandation clinique.
- L'analyse d'images biomedicales mentionnee dans le cahier des charges general n'est pas integree, car le sujet selectionne est un dataset tabulaire de sommeil.

## Conclusion

Le projet respecte un workflow academique complet de data science medicale: importation, exploration, nettoyage, preprocessing, visualisation, exportation et documentation.
