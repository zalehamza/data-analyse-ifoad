from datetime import datetime
from typing import Optional

class Statistics:
    """
    Classe représentant les statistiques d'un joueur NBA
    Association: Statistics a une association avec Player
    """
    
    def __init__(self, player_id: int, season: int, games_played: int = 0,
                 points_per_game: float = 0.0, assists_per_game: float = 0.0,
                 rebounds_per_game: float = 0.0, steals_per_game: float = 0.0,
                 blocks_per_game: float = 0.0, field_goal_percentage: float = 0.0,
                 three_point_percentage: float = 0.0, free_throw_percentage: float = 0.0,
                 minutes_per_game: float = 0.0):
        self.player_id = player_id
        self.season = season
        self.games_played = games_played
        self.points_per_game = points_per_game
        self.assists_per_game = assists_per_game
        self.rebounds_per_game = rebounds_per_game
        self.steals_per_game = steals_per_game
        self.blocks_per_game = blocks_per_game
        self.field_goal_percentage = field_goal_percentage
        self.three_point_percentage = three_point_percentage
        self.free_throw_percentage = free_throw_percentage
        self.minutes_per_game = minutes_per_game
        self.created_at = datetime.now()
        
        # Association avec le joueur
        self.player = None
    
    def set_player(self, player) -> None:
        """Définit le joueur associé (Association)"""
        self.player = player
        player.add_statistics(self)
    
    @property
    def total_points(self) -> float:
        """Calcule le total des points marqués"""
        return self.points_per_game * self.games_played
    
    @property
    def total_assists(self) -> float:
        """Calcule le total des passes décisives"""
        return self.assists_per_game * self.games_played
    
    @property
    def total_rebounds(self) -> float:
        """Calcule le total des rebonds"""
        return self.rebounds_per_game * self.games_played
    
    @property
    def total_minutes(self) -> float:
        """Calcule le total des minutes jouées"""
        return self.minutes_per_game * self.games_played
    
    @property
    def efficiency_rating(self) -> float:
        """Calcule l'indice d'efficacité du joueur"""
        if self.games_played == 0:
            return 0.0
        
        # Formule simplifiée d'efficacité
        efficiency = (self.points_per_game + self.assists_per_game * 2 + 
                     self.rebounds_per_game * 1.5 + self.steals_per_game * 2 + 
                     self.blocks_per_game * 2)
        
        # Pénalité pour les mauvais pourcentages
        if self.field_goal_percentage < 0.4:
            efficiency *= 0.9
        if self.three_point_percentage < 0.3:
            efficiency *= 0.95
        
        return round(efficiency, 2)
    
    @property
    def is_all_star_candidate(self) -> bool:
        """Détermine si le joueur est candidat All-Star"""
        return (self.points_per_game >= 20.0 or 
                self.assists_per_game >= 8.0 or 
                self.rebounds_per_game >= 10.0)
    
    @property
    def is_three_point_shooter(self) -> bool:
        """Détermine si le joueur est un bon tireur à 3 points"""
        return (self.three_point_percentage >= 0.35 and 
                self.games_played >= 20)
    
    @property
    def is_defensive_player(self) -> bool:
        """Détermine si le joueur est un bon défenseur"""
        return (self.steals_per_game >= 1.5 or 
                self.blocks_per_game >= 1.5)
    
    def get_performance_summary(self) -> str:
        """Retourne un résumé des performances"""
        if self.games_played == 0:
            return "Aucune statistique disponible"
        
        summary = f"{self.points_per_game} PPG, {self.assists_per_game} APG, {self.rebounds_per_game} RPG"
        
        if self.steals_per_game > 1.0:
            summary += f", {self.steals_per_game} SPG"
        if self.blocks_per_game > 1.0:
            summary += f", {self.blocks_per_game} BPG"
        
        return summary
    
    def to_dict(self) -> dict:
        """Convertit les statistiques en dictionnaire"""
        return {
            'player_id': self.player_id,
            'season': self.season,
            'games_played': self.games_played,
            'points_per_game': self.points_per_game,
            'assists_per_game': self.assists_per_game,
            'rebounds_per_game': self.rebounds_per_game,
            'steals_per_game': self.steals_per_game,
            'blocks_per_game': self.blocks_per_game,
            'field_goal_percentage': self.field_goal_percentage,
            'three_point_percentage': self.three_point_percentage,
            'free_throw_percentage': self.free_throw_percentage,
            'minutes_per_game': self.minutes_per_game,
            'total_points': self.total_points,
            'total_assists': self.total_assists,
            'total_rebounds': self.total_rebounds,
            'total_minutes': self.total_minutes,
            'efficiency_rating': self.efficiency_rating,
            'is_all_star_candidate': self.is_all_star_candidate,
            'is_three_point_shooter': self.is_three_point_shooter,
            'is_defensive_player': self.is_defensive_player,
            'performance_summary': self.get_performance_summary()
        }
    
    def __str__(self) -> str:
        return f"Saison {self.season}: {self.get_performance_summary()}"
    
    def __repr__(self) -> str:
        return f"<Statistics: {self.season} - {self.get_performance_summary()}>" 