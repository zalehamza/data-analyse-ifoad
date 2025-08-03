import requests
import json
import os
from typing import List, Dict, Optional
from datetime import datetime
from .team import Team
from .player import Player
from .game import Game
from .statistics import Statistics

class NBADataManager:
    """
    Classe principale pour gérer toutes les données NBA
    Composition: NBADataManager contient une composition de Teams, Players, Games et Statistics
    """
    
    def __init__(self):
        self.teams = {}  # Composition: dictionnaire des équipes
        self.players = {}  # Composition: dictionnaire des joueurs
        self.games = {}  # Composition: dictionnaire des matchs
        self.statistics = {}  # Composition: dictionnaire des statistiques
        
        # Configuration API
        self.api_base_url = "https://free-nba.p.rapidapi.com"
        self.api_key = os.getenv('RAPIDAPI_KEY', 'demo-key')
        self.headers = {
            "X-RapidAPI-Key": self.api_key,
            "X-RapidAPI-Host": "free-nba.p.rapidapi.com"
        }
        
        # Initialiser avec des données de démonstration
        self._initialize_demo_data()
    
    def _initialize_demo_data(self):
        """Initialise les données de démonstration"""
        # Créer les équipes
        demo_teams = [
            {"id": 1, "name": "Hawks", "city": "Atlanta", "conference": "East", "division": "Southeast"},
            {"id": 2, "name": "Celtics", "city": "Boston", "conference": "East", "division": "Atlantic"},
            {"id": 3, "name": "Nets", "city": "Brooklyn", "conference": "East", "division": "Atlantic"},
            {"id": 4, "name": "Hornets", "city": "Charlotte", "conference": "East", "division": "Southeast"},
            {"id": 5, "name": "Bulls", "city": "Chicago", "conference": "East", "division": "Central"},
            {"id": 6, "name": "Cavaliers", "city": "Cleveland", "conference": "East", "division": "Central"},
            {"id": 7, "name": "Mavericks", "city": "Dallas", "conference": "West", "division": "Southwest"},
            {"id": 8, "name": "Nuggets", "city": "Denver", "conference": "West", "division": "Northwest"},
            {"id": 9, "name": "Pistons", "city": "Detroit", "conference": "East", "division": "Central"},
            {"id": 10, "name": "Warriors", "city": "Golden State", "conference": "West", "division": "Pacific"},
            {"id": 11, "name": "Rockets", "city": "Houston", "conference": "West", "division": "Southwest"},
            {"id": 12, "name": "Pacers", "city": "Indiana", "conference": "East", "division": "Central"},
            {"id": 13, "name": "Clippers", "city": "LA Clippers", "conference": "West", "division": "Pacific"},
            {"id": 14, "name": "Lakers", "city": "LA Lakers", "conference": "West", "division": "Pacific"},
            {"id": 15, "name": "Grizzlies", "city": "Memphis", "conference": "West", "division": "Southwest"}
        ]
        
        for team_data in demo_teams:
            team = Team(
                id=team_data["id"],
                name=team_data["name"],
                city=team_data["city"],
                conference=team_data["conference"],
                division=team_data["division"]
            )
            self.teams[team.id] = team
        
        # Créer les joueurs de démonstration
        demo_players = [
            {"id": 101, "first_name": "Trae", "last_name": "Young", "position": "G", "height_feet": 6, "height_inches": 1, "weight_pounds": 180, "team_id": 1, "college": "Oklahoma", "birth_date": "1998-09-19"},
            {"id": 102, "first_name": "Jayson", "last_name": "Tatum", "position": "F", "height_feet": 6, "height_inches": 8, "weight_pounds": 210, "team_id": 2, "college": "Duke", "birth_date": "1998-03-03"},
            {"id": 103, "first_name": "LeBron", "last_name": "James", "position": "F", "height_feet": 6, "height_inches": 9, "weight_pounds": 250, "team_id": 14, "college": "St. Vincent-St. Mary HS", "birth_date": "1984-12-30"},
            {"id": 104, "first_name": "Stephen", "last_name": "Curry", "position": "G", "height_feet": 6, "height_inches": 3, "weight_pounds": 185, "team_id": 10, "college": "Davidson", "birth_date": "1988-03-14"},
            {"id": 105, "first_name": "Kevin", "last_name": "Durant", "position": "F", "height_feet": 6, "height_inches": 10, "weight_pounds": 240, "team_id": 13, "college": "Texas", "birth_date": "1988-09-29"}
        ]
        
        for player_data in demo_players:
            player = Player(
                id=player_data["id"],
                first_name=player_data["first_name"],
                last_name=player_data["last_name"],
                position=player_data["position"],
                height_feet=player_data["height_feet"],
                height_inches=player_data["height_inches"],
                weight_pounds=player_data["weight_pounds"],
                team_id=player_data["team_id"],
                college=player_data["college"],
                birth_date=player_data["birth_date"]
            )
            self.players[player.id] = player
            
            # Ajouter le joueur à son équipe
            if player.team_id in self.teams:
                self.teams[player.team_id].add_player(player)
        
        # Créer des statistiques de démonstration
        demo_stats = [
            {"player_id": 101, "season": 2024, "games_played": 76, "points_per_game": 25.3, "assists_per_game": 9.4, "rebounds_per_game": 3.9, "steals_per_game": 1.1, "blocks_per_game": 0.1, "field_goal_percentage": 0.429, "three_point_percentage": 0.335, "free_throw_percentage": 0.886, "minutes_per_game": 35.5},
            {"player_id": 102, "season": 2024, "games_played": 74, "points_per_game": 30.1, "assists_per_game": 4.6, "rebounds_per_game": 8.8, "steals_per_game": 1.0, "blocks_per_game": 0.6, "field_goal_percentage": 0.471, "three_point_percentage": 0.375, "free_throw_percentage": 0.831, "minutes_per_game": 35.9},
            {"player_id": 103, "season": 2024, "games_played": 55, "points_per_game": 25.0, "assists_per_game": 7.3, "rebounds_per_game": 7.9, "steals_per_game": 1.2, "blocks_per_game": 0.6, "field_goal_percentage": 0.541, "three_point_percentage": 0.410, "free_throw_percentage": 0.750, "minutes_per_game": 35.3},
            {"player_id": 104, "season": 2024, "games_played": 56, "points_per_game": 29.4, "assists_per_game": 6.3, "rebounds_per_game": 6.1, "steals_per_game": 0.7, "blocks_per_game": 0.4, "field_goal_percentage": 0.475, "three_point_percentage": 0.425, "free_throw_percentage": 0.923, "minutes_per_game": 32.7},
            {"player_id": 105, "season": 2024, "games_played": 75, "points_per_game": 26.4, "assists_per_game": 5.1, "rebounds_per_game": 6.6, "steals_per_game": 0.8, "blocks_per_game": 1.2, "field_goal_percentage": 0.525, "three_point_percentage": 0.418, "free_throw_percentage": 0.885, "minutes_per_game": 37.2}
        ]
        
        for stats_data in demo_stats:
            stats = Statistics(**stats_data)
            self.statistics[stats_data["player_id"]] = stats
            
            # Associer les statistiques au joueur
            if stats_data["player_id"] in self.players:
                stats.set_player(self.players[stats_data["player_id"]])
        
        # Créer des matchs de démonstration
        demo_games = [
            {"id": 1001, "date": "2024-01-15", "home_team_id": 14, "visitor_team_id": 10, "home_team_score": 120, "visitor_team_score": 115, "season": 2024},
            {"id": 1002, "date": "2024-01-16", "home_team_id": 2, "visitor_team_id": 1, "home_team_score": 108, "visitor_team_score": 102, "season": 2024},
            {"id": 1003, "date": "2024-01-17", "home_team_id": 13, "visitor_team_id": 7, "home_team_score": 125, "visitor_team_score": 118, "season": 2024}
        ]
        
        for game_data in demo_games:
            game = Game(**game_data)
            self.games[game.id] = game
            
            # Associer les équipes au match
            if game_data["home_team_id"] in self.teams:
                game.set_home_team(self.teams[game_data["home_team_id"]])
            if game_data["visitor_team_id"] in self.teams:
                game.set_visitor_team(self.teams[game_data["visitor_team_id"]])
    
    def get_all_teams(self) -> List[Dict]:
        """Retourne toutes les équipes"""
        return [team.to_dict() for team in self.teams.values()]
    
    def get_team_by_id(self, team_id: int) -> Optional[Team]:
        """Retourne une équipe par son ID"""
        return self.teams.get(team_id)
    
    def get_team_players(self, team_id: int) -> List[Dict]:
        """Retourne les joueurs d'une équipe"""
        team = self.get_team_by_id(team_id)
        if team:
            return [player.to_dict() for player in team.players]
        return []
    
    def get_all_players(self) -> List[Dict]:
        """Retourne tous les joueurs"""
        return [player.to_dict() for player in self.players.values()]
    
    def get_player_by_id(self, player_id: int) -> Optional[Player]:
        """Retourne un joueur par son ID"""
        return self.players.get(player_id)
    
    def get_player_stats(self, player_id: int) -> List[Dict]:
        """Retourne les statistiques d'un joueur"""
        player = self.get_player_by_id(player_id)
        if player:
            return [stats.to_dict() for stats in player.statistics]
        return []
    
    def get_recent_games(self, limit: int = 10) -> List[Dict]:
        """Retourne les matchs récents"""
        sorted_games = sorted(self.games.values(), key=lambda x: x.date, reverse=True)
        return [game.to_dict() for game in sorted_games[:limit]]
    
    def add_player(self, player_data: Dict) -> bool:
        """Ajoute un nouveau joueur"""
        try:
            # Générer un nouvel ID
            new_id = max(self.players.keys()) + 1 if self.players else 1
            
            player = Player(
                id=new_id,
                first_name=player_data['name'].split()[0],
                last_name=' '.join(player_data['name'].split()[1:]) if len(player_data['name'].split()) > 1 else '',
                position=player_data['position'],
                height_feet=int(player_data['height'].split("'")[0]),
                height_inches=int(player_data['height'].split("'")[1].replace('"', '')),
                weight_pounds=int(player_data['weight']),
                team_id=player_data['team_id'],
                college=player_data.get('college', ''),
                birth_date=player_data.get('birth_date')
            )
            
            self.players[player.id] = player
            
            # Ajouter le joueur à son équipe
            if player.team_id in self.teams:
                self.teams[player.team_id].add_player(player)
            
            return True
        except Exception as e:
            print(f"Erreur lors de l'ajout du joueur: {e}")
            return False
    
    def search_players(self, query: str) -> List[Dict]:
        """Recherche des joueurs par nom"""
        query = query.lower()
        results = []
        
        for player in self.players.values():
            if (query in player.first_name.lower() or 
                query in player.last_name.lower() or 
                query in player.full_name.lower()):
                results.append(player.to_dict())
        
        return results
    
    def get_team_stats(self, team_id: int) -> Dict:
        """Retourne les statistiques d'une équipe"""
        team = self.get_team_by_id(team_id)
        if team:
            return team.get_team_stats()
        return {}
    
    def get_league_leaders(self, stat_type: str = "points") -> List[Dict]:
        """Retourne les leaders de la ligue pour une statistique donnée"""
        if not self.players:
            return []
        
        leaders = []
        for player in self.players.values():
            latest_stats = player.get_latest_stats()
            if latest_stats:
                stat_value = getattr(latest_stats, f"{stat_type}_per_game", 0)
                leaders.append({
                    'player': player.to_dict(),
                    'value': stat_value,
                    'stats': latest_stats.to_dict()
                })
        
        # Trier par valeur décroissante
        leaders.sort(key=lambda x: x['value'], reverse=True)
        return leaders[:10] 