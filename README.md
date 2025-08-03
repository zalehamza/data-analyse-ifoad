# NBA Data Analysis - Application d'analyse de données NBA

## Description

Application web développée en Python avec Flask pour l'analyse de données NBA. Cette application permet aux managers d'équipes NBA de gérer et d'analyser les données de leur équipe, incluant les joueurs, les statistiques, les résultats de matchs et plus encore.

## Fonctionnalités

### 🏀 Gestion des Équipes
- Liste complète des 30 équipes NBA
- Détails des équipes avec conférences et divisions
- Effectifs par équipe
- Statistiques d'équipe

### 👤 Gestion des Joueurs
- Base de données des joueurs NBA
- Informations détaillées (taille, poids, âge, université)
- Statistiques complètes (points, passes, rebonds, etc.)
- Recherche et filtrage des joueurs

### 📊 Statistiques Avancées
- Points par match (PPG)
- Passes décisives par match (APG)
- Rebonds par match (RPG)
- Pourcentages de tir (FG%, 3P%, FT%)
- Indice d'efficacité
- Accomplissements (All-Star, tireur 3 points, etc.)

### 🏆 Résultats de Matchs
- Historique des matchs récents
- Scores et résultats détaillés
- Analyse des matchs (serrés, hauts scores)
- Statistiques de performance

### ➕ Ajout de Joueurs
- Formulaire d'ajout de nouveaux joueurs
- Validation des données
- Intégration automatique dans les équipes

## Architecture du Projet

### Classes Principales (5 classes avec relations)

1. **Person** (Classe abstraite de base)
   - Attributs communs aux personnes
   - Méthodes abstraites pour le rôle

2. **Player** (Hérite de Person)
   - **Héritage** : Player hérite de Person
   - **Association** : Player a une association avec Team
   - Gestion des statistiques et informations spécifiques aux joueurs

3. **Team** (Gestion des équipes)
   - **Agrégation** : Team contient une agrégation de Players
   - **Association** : Team a une association avec Game
   - Gestion des effectifs et statistiques d'équipe

4. **Game** (Gestion des matchs)
   - **Association** : Game a une association avec Team (home_team et visitor_team)
   - Calcul des résultats et analyses de matchs

5. **Statistics** (Statistiques des joueurs)
   - **Association** : Statistics a une association avec Player
   - Calculs d'efficacité et d'accomplissements

6. **NBADataManager** (Gestionnaire principal)
   - **Composition** : Contient une composition de Teams, Players, Games et Statistics
   - Interface avec l'API NBA
   - Gestion des données de démonstration

## Installation

### Prérequis
- Python 3.8 ou supérieur
- pip (gestionnaire de paquets Python)

### Étapes d'installation

1. **Cloner le projet**
```bash
git clone <url-du-repo>
cd nba-data-analysis
```

2. **Créer un environnement virtuel**
```bash
python -m venv venv
```

3. **Activer l'environnement virtuel**
```bash
# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

4. **Installer les dépendances**
```bash
pip install -r requirements.txt
```

5. **Configurer les variables d'environnement**
```bash
# Créer le fichier .env
cp .env.example .env

# Éditer le fichier .env avec vos clés API
RAPIDAPI_KEY=votre_cle_api_ici
SECRET_KEY=votre_cle_secrete_ici
```

6. **Lancer l'application**
```bash
python app.py
```

7. **Accéder à l'application**
Ouvrez votre navigateur et allez à : `http://localhost:5000`

## Configuration API

### RapidAPI NBA
L'application utilise l'API NBA via RapidAPI :
- URL : https://rapidapi.com/theapiguy/api/free-nba/
- Obtenez votre clé API sur RapidAPI
- Ajoutez la clé dans le fichier `.env`

### Variables d'environnement
```env
RAPIDAPI_KEY=votre_cle_api_rapidapi
SECRET_KEY=votre_cle_secrete_flask
```

## Structure du Projet

```
nba-data-analysis/
├── app.py                 # Application principale Flask
├── requirements.txt       # Dépendances Python
├── README.md             # Documentation
├── .env                  # Variables d'environnement
├── models/               # Classes du modèle
│   ├── __init__.py
│   ├── person.py         # Classe abstraite Person
│   ├── player.py         # Classe Player (hérite de Person)
│   ├── team.py           # Classe Team
│   ├── game.py           # Classe Game
│   ├── statistics.py     # Classe Statistics
│   └── nba_data_manager.py # Gestionnaire principal
└── templates/            # Templates HTML
    ├── base.html         # Template de base
    ├── index.html        # Page d'accueil
    ├── teams.html        # Liste des équipes
    ├── team_details.html # Détails d'équipe
    ├── players.html      # Liste des joueurs
    ├── player_details.html # Détails de joueur
    ├── games.html        # Résultats de matchs
    └── add_player.html   # Formulaire d'ajout
```

## Utilisation

### Navigation
- **Accueil** : Vue d'ensemble et actions rapides
- **Équipes** : Liste des équipes NBA avec filtres
- **Joueurs** : Base de données des joueurs avec recherche
- **Matchs** : Résultats et statistiques des matchs
- **Ajouter Joueur** : Formulaire d'ajout de nouveaux joueurs

### Fonctionnalités principales

#### Recherche et Filtrage
- Recherche par nom pour les équipes et joueurs
- Filtrage par conférence et division pour les équipes
- Filtrage par position et équipe pour les joueurs

#### Statistiques
- Statistiques détaillées par joueur
- Calculs d'efficacité et d'accomplissements
- Analyses de performance d'équipe

#### Ajout de Données
- Formulaire d'ajout de joueurs avec validation
- Intégration automatique dans les équipes
- Gestion des erreurs et validation

## API Endpoints

### Équipes
- `GET /teams` - Liste des équipes
- `GET /team/<id>` - Détails d'une équipe
- `GET /api/teams` - API JSON des équipes

### Joueurs
- `GET /players` - Liste des joueurs
- `GET /player/<id>` - Détails d'un joueur
- `GET /api/players` - API JSON des joueurs
- `GET /api/player/<id>/stats` - Statistiques d'un joueur

### Matchs
- `GET /games` - Résultats des matchs

### Ajout
- `GET /add_player` - Formulaire d'ajout
- `POST /add_player` - Ajout d'un joueur

## Technologies Utilisées

- **Backend** : Python 3.8+, Flask
- **Frontend** : HTML5, CSS3, JavaScript, Bootstrap 5
- **API** : RapidAPI NBA
- **Base de données** : Données en mémoire (démo)
- **Validation** : JavaScript côté client, Python côté serveur

## Bonnes Pratiques Implémentées

### Architecture
- **Séparation des responsabilités** : Modèles, vues, contrôleurs
- **Programmation orientée objet** : 5 classes avec relations
- **Design patterns** : Composition, Agrégation, Association, Héritage

### Code
- **Documentation** : Docstrings complètes
- **Gestion d'erreurs** : Try/catch et validation
- **Sécurité** : Variables d'environnement, validation des entrées
- **Performance** : Cache des données, requêtes optimisées

### Interface
- **Responsive design** : Bootstrap 5
- **UX moderne** : Animations, icônes, couleurs NBA
- **Accessibilité** : Labels, navigation claire
- **Validation** : Feedback utilisateur en temps réel

## Relations entre Classes

### Héritage
- `Player` hérite de `Person`

### Association
- `Player` ↔ `Team` (un joueur appartient à une équipe)
- `Game` ↔ `Team` (un match implique deux équipes)
- `Statistics` ↔ `Player` (des statistiques appartiennent à un joueur)

### Agrégation
- `Team` contient une agrégation de `Players`

### Composition
- `NBADataManager` contient une composition de `Teams`, `Players`, `Games`, `Statistics`

## Développement

### Ajout de nouvelles fonctionnalités
1. Créer les modèles dans `models/`
2. Ajouter les routes dans `app.py`
3. Créer les templates dans `templates/`
4. Tester et documenter

### Tests
```bash
# Lancer l'application en mode développement
python app.py
```

### Déploiement
L'application peut être déployée sur :
- Heroku
- PythonAnywhere
- VPS avec Gunicorn
- Docker

## Licence

Ce projet est développé à des fins éducatives et de démonstration.

## Support

Pour toute question ou problème :
1. Vérifiez la documentation
2. Consultez les logs de l'application
3. Vérifiez la configuration API

---

**Développé avec ❤️ pour l'analyse de données NBA** 