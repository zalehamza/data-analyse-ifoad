from typing import List, Optional, TYPE_CHECKING
from .player import Player

if TYPE_CHECKING:
    from .game import Game

class Team:
    """
    Classe représentant une équipe NBA
    Agrégation: Team contient une agrégation de Players
    Association: Team a une association avec Game
    """
    
    def __init__(self, id: int, name: str, city: str, conference: str, division: str):
        self.id = id
        self.name = name
        self.city = city
        self.conference = conference
        self.division = division
        self.players = []  # Agrégation: liste des joueurs de l'équipe
        self.games = []    # Association: liste des matchs de l'équipe
        self.wins = 0
        self.losses = 0
    
    @property
    def full_name(self) -> str:
        """Retourne le nom complet de l'équipe"""
        return f"{self.city} {self.name}"
    
    @property
    def win_percentage(self) -> float:
        """Calcule le pourcentage de victoires"""
        total_games = self.wins + self.losses
        if total_games == 0:
            return 0.0
        return round((self.wins / total_games) * 100, 1)
    
    @property
    def record(self) -> str:
        """Retourne le bilan de l'équipe"""
        return f"{self.wins}-{self.losses}"
    
    def add_player(self, player: Player) -> None:
        """Ajoute un joueur à l'équipe (Agrégation)"""
        if player not in self.players:
            self.players.append(player)
            player.team_id = self.id
    
    def remove_player(self, player: Player) -> None:
        """Retire un joueur de l'équipe"""
        if player in self.players:
            self.players.remove(player)
            player.team_id = None
    
    def get_players_by_position(self, position: str) -> List[Player]:
        """Retourne les joueurs par position"""
        return [player for player in self.players if player.position == position]
    
    def get_active_players(self) -> List[Player]:
        """Retourne les joueurs actifs"""
        return [player for player in self.players if player.is_active]
    
    def add_game(self, game: 'Game') -> None:
        """Ajoute un match à l'équipe (Association)"""
        if game not in self.games:
            self.games.append(game)
    
    def get_recent_games(self, limit: int = 10) -> List['Game']:
        """Retourne les matchs récents de l'équipe"""
        sorted_games = sorted(self.games, key=lambda x: x.date, reverse=True)
        return sorted_games[:limit]
    
    def get_team_stats(self) -> dict:
        """Calcule les statistiques de l'équipe"""
        active_players = self.get_active_players()
        if not active_players:
            return {}
        
        total_points = 0
        total_assists = 0
        total_rebounds = 0
        total_games = 0
        
        for player in active_players:
            latest_stats = player.get_latest_stats()
            if latest_stats:
                total_points += latest_stats.points_per_game * latest_stats.games_played
                total_assists += latest_stats.assists_per_game * latest_stats.games_played
                total_rebounds += latest_stats.rebounds_per_game * latest_stats.games_played
                total_games = max(total_games, latest_stats.games_played)
        
        if total_games == 0:
            return {}
        
        return {
            'avg_points_per_game': round(total_points / total_games, 1),
            'avg_assists_per_game': round(total_assists / total_games, 1),
            'avg_rebounds_per_game': round(total_rebounds / total_games, 1),
            'total_players': len(active_players),
            'win_percentage': self.win_percentage,
            'record': self.record
        }
    
    def to_dict(self) -> dict:
        """Convertit l'équipe en dictionnaire"""
        return {
            'id': self.id,
            'name': self.name,
            'city': self.city,
            'full_name': self.full_name,
            'conference': self.conference,
            'division': self.division,
            'wins': self.wins,
            'losses': self.losses,
            'record': self.record,
            'win_percentage': self.win_percentage,
            'player_count': len(self.players)
        }
    
    def __str__(self) -> str:
        return f"{self.full_name} ({self.record})"
    
    def __repr__(self) -> str:
        return f"<Team: {self.full_name}>" 