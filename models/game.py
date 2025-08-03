from datetime import datetime
from typing import Optional, TYPE_CHECKING

if TYPE_CHECKING:
    from .team import Team

class Game:
    """
    Classe représentant un match NBA
    Association: Game a une association avec Team (home_team et visitor_team)
    """
    
    def __init__(self, id: int, date: str, home_team_id: int, visitor_team_id: int,
                 home_team_score: int = 0, visitor_team_score: int = 0, 
                 season: int = None, status: str = "Final"):
        self.id = id
        self.date = datetime.strptime(date, "%Y-%m-%d") if isinstance(date, str) else date
        self.home_team_id = home_team_id
        self.visitor_team_id = visitor_team_id
        self.home_team_score = home_team_score
        self.visitor_team_score = visitor_team_score
        self.season = season or datetime.now().year
        self.status = status
        
        # Associations avec les équipes
        self.home_team = None
        self.visitor_team = None
    
    def set_home_team(self, team: 'Team') -> None:
        """Définit l'équipe à domicile (Association)"""
        self.home_team = team
        team.add_game(self)
    
    def set_visitor_team(self, team: 'Team') -> None:
        """Définit l'équipe visiteur (Association)"""
        self.visitor_team = team
        team.add_game(self)
    
    @property
    def winner(self) -> Optional['Team']:
        """Retourne l'équipe gagnante"""
        if self.status != "Final":
            return None
        
        if self.home_team_score > self.visitor_team_score:
            return self.home_team
        elif self.visitor_team_score > self.home_team_score:
            return self.visitor_team
        else:
            return None  # Match nul
    
    @property
    def loser(self) -> Optional['Team']:
        """Retourne l'équipe perdante"""
        if self.status != "Final":
            return None
        
        if self.home_team_score < self.visitor_team_score:
            return self.home_team
        elif self.visitor_team_score < self.home_team_score:
            return self.visitor_team
        else:
            return None  # Match nul
    
    @property
    def total_points(self) -> int:
        """Retourne le total des points marqués"""
        return self.home_team_score + self.visitor_team_score
    
    @property
    def point_difference(self) -> int:
        """Retourne la différence de points"""
        return abs(self.home_team_score - self.visitor_team_score)
    
    @property
    def is_close_game(self) -> bool:
        """Détermine si c'était un match serré (différence ≤ 5 points)"""
        return self.point_difference <= 5
    
    @property
    def is_high_scoring(self) -> bool:
        """Détermine si c'était un match à haut score (≥ 220 points)"""
        return self.total_points >= 220
    
    def get_match_summary(self) -> str:
        """Retourne un résumé du match"""
        if not self.home_team or not self.visitor_team:
            return f"Match #{self.id} - {self.date.strftime('%Y-%m-%d')}"
        
        home_name = self.home_team.name
        visitor_name = self.visitor_team.name
        
        if self.status == "Final":
            if self.winner:
                winner_name = self.winner.name
                loser_name = self.loser.name
                return f"{winner_name} {self.home_team_score if self.winner == self.home_team else self.visitor_team_score} - {loser_name} {self.visitor_team_score if self.winner == self.home_team else self.home_team_score}"
            else:
                return f"{home_name} {self.home_team_score} - {visitor_name} {self.visitor_team_score} (Match nul)"
        else:
            return f"{home_name} vs {visitor_name} - {self.status}"
    
    def to_dict(self) -> dict:
        """Convertit le match en dictionnaire"""
        return {
            'id': self.id,
            'date': self.date.strftime("%Y-%m-%d"),
            'home_team_id': self.home_team_id,
            'visitor_team_id': self.visitor_team_id,
            'home_team_name': self.home_team.name if self.home_team else None,
            'visitor_team_name': self.visitor_team.name if self.visitor_team else None,
            'home_team_score': self.home_team_score,
            'visitor_team_score': self.visitor_team_score,
            'total_points': self.total_points,
            'point_difference': self.point_difference,
            'winner': self.winner.name if self.winner else None,
            'loser': self.loser.name if self.loser else None,
            'status': self.status,
            'season': self.season,
            'is_close_game': self.is_close_game,
            'is_high_scoring': self.is_high_scoring
        }
    
    def __str__(self) -> str:
        return self.get_match_summary()
    
    def __repr__(self) -> str:
        return f"<Game: {self.get_match_summary()}>" 