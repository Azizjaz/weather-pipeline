markdown#  Weather Data Pipeline

Pipeline ETL automatisé qui collecte, transforme et stocke les données météo de 3 villes en temps réel via l'API Open-Meteo.

## Architecture
Open-Meteo API → Extract → Transform → Load → CSV + Graphiques

## Fonctionnement

- **Extract** : Appel à l'API Open-Meteo pour récupérer les prévisions météo de Paris, Londres et Tunis sur 7 jours
- **Transform** : Nettoyage et structuration des données avec Pandas
- **Load** : Export en CSV + génération automatique de graphiques + rapport statistique

## Technologies

- Python 3.14
- Pandas — manipulation et transformation des données
- Matplotlib — visualisation des données
- Requests — appels API REST
- Open-Meteo API — données météo gratuites sans clé API

## Lancer le projet

```bash
pip install -r requirements.txt
python pipeline.py
```

## Output

- Fichier CSV avec 504 lignes de données horaires sur 7 jours
- Graphiques comparatifs température / précipitations / vent
- Rapport statistique automatique dans le terminal

## Concepts appliqués

- Architecture ETL (Extract, Transform, Load)
- Consommation d'API REST
- Manipulation et analyse de données avec Pandas
- Visualisation de données avec Matplotlib
- Pipeline multi-sources scalable
