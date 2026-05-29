# Projet Data Science — Analyse de la Location de Vélos en Libre-Service

> TP réalisé dans le cadre du **MS Expert Big Data Engineer 2025**  
> Université de Technologie de Troyes (UTT) — UE08 : Data Science par l'application

---

## Contexte

Un organisme de gestion d'un système de location de vélos en libre-service (type Vélib') cherche à **optimiser la planification de ses équipes de maintenance** pour répondre au mieux à la demande de ses clients.

**Mission :** Construire un modèle capable de prédire le nombre de vélos loués par heure, afin d'anticiper les pics de fréquentation et d'organiser les interventions techniques aux moments les plus opportuns.

La démarche suit la méthodologie du **POC (Proof of Concept)** : exploration des données, analyse exploratoire, feature engineering, puis modélisation et évaluation.

---

## Présentation du jeu de données

Le dataset `velo.csv` contient **17 379 relevés horaires** couvrant deux années de locations (2011–2012).

| Variable | Type | Description |
|---|---|---|
| `dteday` | Date | Date du relevé |
| `season` | Catégorielle | Saison : 1=Hiver, 2=Printemps, 3=Été, 4=Automne |
| `mnth` | Catégorielle | Mois (1 à 12) |
| `hr` | Catégorielle | Heure de la journée (0 à 23) |
| `holiday` | Binaire | 1 si jour de vacances scolaires |
| `weekday` | Catégorielle | Jour de la semaine (0=Dimanche) |
| `weathersit` | Catégorielle | Météo : 1=Clair, 2=Brouillard, 3=Pluie légère, 4=Fortes averses |
| `temp` | Numérique | Température en °C |
| `atemp` | Numérique | Température ressentie en °C |
| `hum` | Numérique | Taux d'humidité (1 664 valeurs manquantes ~9,5%) |
| `windspeed` | Numérique | Vitesse du vent |
| `casual` | Numérique | Locations par usagers non-abonnés |
| `registered` | Numérique | Locations par usagers abonnés |
| `cnt` | Numérique | **Variable cible** — nombre total de locations |

**Points de vigilance identifiés lors de l'exploration :**
- La variable `hum` présente ~9,5% de valeurs manquantes → traitées par imputation itérative
- La variable `hum` contient des valeurs à 0, physiquement improbables (outliers)
- `temp` et `atemp` sont quasi-parfaitement corrélées (colinéarité) → `atemp` exclue du modèle

---

## Analyse Exploratoire

### Influence des conditions météorologiques

La demande de location chute drastiquement dès l'apparition de conditions défavorables. Par temps clair, la demande médiane est maximale ; elle s'effondre sous la pluie, ce qui représente une **opportunité directe pour planifier la maintenance préventive** lors des épisodes pluvieux.

<p align="center">
  <img src="notebook/graph_meteo.png" width="600"/>
</p>

### Saisonnalité

L'été et l'automne concentrent la majorité des locations grâce à des conditions climatiques favorables. L'hiver constitue la période creuse idéale pour les **révisions techniques du parc**, afin de garantir une disponibilité maximale dès le printemps.

<p align="center">
  <img src="notebook/graph_saisons.png" width="600"/>
</p>

### Impact des jours fériés et vacances

La demande médiane est légèrement plus faible lors des congés scolaires, confirmant que le volume est **principalement porté par les abonnés** dans le cadre de leurs trajets domicile-travail quotidiens.

<p align="center">
  <img src="notebook/graph_vacances.png" width="600"/>
</p>

### Profil des usagers : abonnés vs occasionnels

Les deux profils ont des comportements radicalement différents. Les **abonnés** génèrent deux pics intenses à 8h et 17h (trajets professionnels), tandis que les **occasionnels** affichent une courbe en dôme sur la journée, typique d'un usage de loisirs.

<p align="center">
  <img src="notebook/graph_usagers.png" width="600"/>
</p>

Cette distinction est capitale pour la maintenance : la redistribution des vélos entre stations doit s'aligner sur les besoins des abonnés en semaine, tandis que l'entretien mécanique général suit le rythme des occasionnels le week-end.

---

## Feature Engineering

Une variable `is_rush_hour` a été créée pour capturer les heures de pointe (7h–9h et 16h–19h, en jours ouvrés non fériés). Son apport est statistiquement majeur :

| Contexte | Moyenne de locations (`cnt`) |
|---|---|
| Heure normale | ~141 vélos |
| Heure de pointe | ~381 vélos |

### Matrice de corrélations

La heatmap confirme que `is_rush_hour` surpasse les variables calendaires classiques en termes de corrélation avec la cible. Elle révèle aussi la colinéarité quasi-parfaite entre `temp` et `atemp`, justifiant la suppression de l'une d'elles.

<p align="center">
  <img src="notebook/heatmap_correlation_finale.png" width="650"/>
</p>

---

## Clustering non-supervisé (K-Means)

Pour explorer la structure des données sans hypothèse préalable, un **K-Means à 3 clusters** a été appliqué sur les profils horaires moyens (casual vs registered), après normalisation.

### Segmentation par heure de la journée

<p align="center">
  <img src="notebook/clustering_kmeans_hours.png" width="600"/>
</p>

### Résultat final : 3 profils d'usage distincts

<p align="center">
  <img src="notebook/clustering_kmeans_final.png" width="650"/>
</p>

| Cluster | Heures concernées | Profil |
|---|---|---|
| Activité faible | Nuit (0h–6h) | Fenêtre idéale pour la maintenance lourde |
| Activité modérée | Journée hors pics | Usage mixte loisirs / proximité |
| Pics pendulaires | 8h et 17h–18h | Disponibilité maximale requise |

---

## Modélisation Prédictive

### Pipeline de prétraitement

1. **Imputation itérative** des valeurs manquantes de `hum` (basée sur les corrélations avec les autres variables)
2. **Encodage One-Hot** des variables catégorielles (`season`, `weathersit`, `weekday`) avec `drop_first=True` pour éviter la multicollinéarité
3. **Séparation** : 80% entraînement / 20% test (`random_state=42`)

### Résultats

Un modèle de **Régression Linéaire** a été utilisé comme baseline, puis régularisé (Ridge / Lasso) et optimisé par **GridSearchCV**.

| Modèle | R² (test) |
|---|---|
| Régression Linéaire (baseline) | ~0.59 |
| Ridge (α=1.0) | 0.591 |
| Lasso (α=1.08) | 0.584 |
| Ridge optimisé (GridSearchCV, α=0.1) | 0.583 |

Le score R² ≈ 0.59 représente le **plafond de la régression linéaire** sur ce jeu de données. Les erreurs résiduelles traduisent la non-linéarité des relations (pics horaires, interactions météo×heure), ce qui justifie le recours à des modèles plus complexes comme les **Random Forests** pour la suite.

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
