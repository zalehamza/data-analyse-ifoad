from flask import Flask, render_template, request, jsonify, redirect, url_for, flash
from models.nba_data_manager import NBADataManager
from models.player import Player
from models.team import Team
from models.game import Game
from models.statistics import Statistics
import os
from dotenv import load_dotenv

# Charger les variables d'environnement
load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv('SECRET_KEY', 'nba-secret-key-2024')

# Initialiser le gestionnaire de données NBA
nba_manager = NBADataManager()

@app.route('/')
def index():
    """Page d'accueil de l'application"""
    return render_template('index.html')

@app.route('/teams')
def teams():
    """Afficher la liste des équipes"""
    teams_data = nba_manager.get_all_teams()
    return render_template('teams.html', teams=teams_data)

@app.route('/team/<int:team_id>')
def team_details(team_id):
    """Afficher les détails d'une équipe et ses joueurs"""
    team = nba_manager.get_team_by_id(team_id)
    players = nba_manager.get_team_players(team_id)
    return render_template('team_details.html', team=team, players=players)

@app.route('/players')
def players():
    """Afficher la liste des joueurs"""
    players_data = nba_manager.get_all_players()
    return render_template('players.html', players=players_data)

@app.route('/player/<int:player_id>')
def player_details(player_id):
    """Afficher les détails d'un joueur et ses statistiques"""
    player = nba_manager.get_player_by_id(player_id)
    stats = nba_manager.get_player_stats(player_id)
    return render_template('player_details.html', player=player, stats=stats)

@app.route('/games')
def games():
    """Afficher les résultats des matchs"""
    games_data = nba_manager.get_recent_games()
    return render_template('games.html', games=games_data)

@app.route('/add_player', methods=['GET', 'POST'])
def add_player():
    """Ajouter un nouveau joueur"""
    if request.method == 'POST':
        try:
            player_data = {
                'name': request.form['name'],
                'position': request.form['position'],
                'team_id': int(request.form['team_id']),
                'height': request.form['height'],
                'weight': request.form['weight'],
                'birth_date': request.form['birth_date'],
                'college': request.form['college']
            }
            
            success = nba_manager.add_player(player_data)
            if success:
                flash('Joueur ajouté avec succès!', 'success')
                return redirect(url_for('players'))
            else:
                flash('Erreur lors de l\'ajout du joueur', 'error')
        except Exception as e:
            flash(f'Erreur: {str(e)}', 'error')
    
    teams = nba_manager.get_all_teams()
    return render_template('add_player.html', teams=teams)

@app.route('/api/teams')
def api_teams():
    """API endpoint pour les équipes"""
    teams = nba_manager.get_all_teams()
    return jsonify(teams)

@app.route('/api/players')
def api_players():
    """API endpoint pour les joueurs"""
    players = nba_manager.get_all_players()
    return jsonify(players)

@app.route('/api/player/<int:player_id>/stats')
def api_player_stats(player_id):
    """API endpoint pour les statistiques d'un joueur"""
    stats = nba_manager.get_player_stats(player_id)
    return jsonify(stats)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000) 