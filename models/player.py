from .person import Person
from .statistics import Statistics
from typing import List, Optional

class Player(Person):
    """
    Classe représentant un joueur NBA
    Héritage: Player hérite de Person
    Association: Player a une association avec Team
    """
    
    def __init__(self, id: int, first_name: str, last_name: str, position: str, 
                 height_feet: int, height_inches: int, weight_pounds: int,
                 team_id: int = None, college: str = None, birth_date: str = None):
        super().__init__(id, first_name, last_name, birth_date)
        self.position = position
        self.height_feet = height_feet
        self.height_inches = height_inches
        self.weight_pounds = weight_pounds
        self.team_id = team_id
        self.college = college
        self.statistics = []  # Liste des statistiques du joueur
        self.is_active = True
    
    @property
    def height_in_cm(self) -> float:
        """Convertit la taille en centimètres"""
        total_inches = (self.height_feet * 12) + self.height_inches
        return total_inches * 2.54
    
    @property
    def weight_in_kg(self) -> float:
        """Convertit le poids en kilogrammes"""
        return self.weight_pounds * 0.453592
    
    @property
    def height_display(self) -> str:
        """Retourne la taille formatée"""
        return f"{self.height_feet}'{self.height_inches}\""
    
    def get_role(self) -> str:
        """Implémentation de la méthode abstraite"""
        return f"Joueur NBA - {self.position}"
    
    def add_statistics(self, stats: Statistics) -> None:
        """Ajoute des statistiques au joueur (Association)"""
        self.statistics.append(stats)
    
    def get_latest_stats(self) -> Optional[Statistics]:
        """Retourne les dernières statistiques du joueur"""
        if self.statistics:
            return max(self.statistics, key=lambda x: x.season)
        return None
    
    def get_career_averages(self) -> dict:
        """Calcule les moyennes de carrière du joueur"""
        if not self.statistics:
            return {}
        
        total_games = sum(stats.games_played for stats in self.statistics)
        if total_games == 0:
            return {}
        
        total_points = sum(stats.points_per_game * stats.games_played for stats in self.statistics)
        total_assists = sum(stats.assists_per_game * stats.games_played for stats in self.statistics)
        total_rebounds = sum(stats.rebounds_per_game * stats.games_played for stats in self.statistics)
        
        return {
            'points_per_game': round(total_points / total_games, 1),
            'assists_per_game': round(total_assists / total_games, 1),
            'rebounds_per_game': round(total_rebounds / total_games, 1),
            'total_games': total_games
        }
    
    def to_dict(self) -> dict:
        """Convertit le joueur en dictionnaire"""
        return {
            'id': self.id,
            'first_name': self.first_name,
            'last_name': self.last_name,
            'full_name': self.full_name,
            'position': self.position,
            'height_feet': self.height_feet,
            'height_inches': self.height_inches,
            'height_display': self.height_display,
            'weight_pounds': self.weight_pounds,
            'team_id': self.team_id,
            'college': self.college,
            'birth_date': self.birth_date,
            'age': self.age,
            'is_active': self.is_active
        } 