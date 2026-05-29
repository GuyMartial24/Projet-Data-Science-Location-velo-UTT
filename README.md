# Projet Data Science — Analyse de la Location de Vélos

> TP réalisé dans le cadre du **MS Expert Big Data Engineer 2025**  
> Université de Technologie de Troyes (UTT) — UE08 : Data Science par l'application

---

## Objectifs

Ce projet explore un jeu de données de location de vélos en libre-service afin de :

- Analyser les tendances d'utilisation selon les conditions météorologiques, les saisons et les jours fériés
- Identifier les profils d'usagers (occasionnels vs abonnés)
- Construire des modèles de clustering (K-Means) pour segmenter les comportements de location
- Produire des visualisations exploratoires et analytiques

---

## Structure du projet

```
.
├── data/
│   └── input/
├── notebook/
│   ├── TP_velo_sujet.ipynb                          # Notebook principal
│   ├── TP_velo_sujet_Guy_Martial_GADJEU_KAMENI.html # Export HTML
│   ├── velo.csv                                     # Jeu de données
│   ├── clustering_kmeans_final.png
│   ├── clustering_kmeans_hours.png
│   ├── graph_meteo.png
│   ├── graph_saisons.png
│   ├── graph_usagers.png
│   ├── graph_vacances.png
│   ├── heatmap_correlation_finale.png
│   └── export_html.py
└── requirements/
    └── requirements.txt
```

---

## Analyses réalisées

| Analyse | Description |
|---|---|
| Météo & location | Impact de la température, humidité et vitesse du vent sur les locations |
| Saisonnalité | Variation de la demande selon les saisons |
| Jours fériés & vacances | Différences de comportement en jours ouvrés vs fériés |
| Profil usagers | Comparaison abonnés (registered) vs occasionnels (casual) |
| Corrélations | Heatmap des variables numériques |
| Clustering K-Means | Segmentation temporelle et comportementale des locations |

---

## Visualisations

### Analyse exploratoire

<table>
  <tr>
    <td align="center"><img src="notebook/graph_meteo.png" width="300"/><br><sub>Impact des conditions météo</sub></td>
    <td align="center"><img src="notebook/graph_saisons.png" width="300"/><br><sub>Variation saisonnière</sub></td>
  </tr>
  <tr>
    <td align="center"><img src="notebook/graph_usagers.png" width="300"/><br><sub>Profil des usagers (abonnés vs occasionnels)</sub></td>
    <td align="center"><img src="notebook/graph_vacances.png" width="300"/><br><sub>Impact jours fériés & vacances</sub></td>
  </tr>
</table>

### Corrélations & Clustering

<table>
  <tr>
    <td align="center"><img src="notebook/heatmap_correlation_finale.png" width="300"/><br><sub>Heatmap des corrélations</sub></td>
    <td align="center"><img src="notebook/clustering_kmeans_final.png" width="300"/><br><sub>Clustering K-Means (résultat final)</sub></td>
  </tr>
  <tr>
    <td align="center"><img src="notebook/clustering_kmeans_hours.png" width="300"/><br><sub>Clustering K-Means par heure</sub></td>
    <td></td>
  </tr>
</table>

---

## Stack technique

| Outil | Version |
|---|---|
| Python | 3.x |
| pandas | 2.2.3 |
| scikit-learn | 1.6.0 |
| matplotlib | 3.10.0 |
| seaborn | 0.13.2 |
| JupyterLab | 4.3.4 |

---

## Installation & exécution

```bash
# Cloner le repo
git clone https://github.com/GuyMartial24/Projet-Data-Science-Location-velo-UTT.git
cd Projet-Data-Science-Location-velo-UTT

# Installer les dépendances
pip install -r requirements/requirements.txt

# Lancer JupyterLab
jupyter lab notebook/TP_velo_sujet.ipynb
```

---

## Auteur

**Guy Martial GADJEU KAMENI**  
MS Expert Big Data Engineer — UTT Troyes, promotion 2025  
[GitHub](https://github.com/GuyMartial24)
