from abc import ABC, abstractmethod
from datetime import datetime

class Person(ABC):
    """
    Classe abstraite de base pour toutes les personnes dans l'organisation NBA
    Héritage: Player hérite de Person
    """
    
    def __init__(self, id: int, first_name: str, last_name: str, birth_date: str = None):
        self.id = id
        self.first_name = first_name
        self.last_name = last_name
        self.birth_date = birth_date
        self.created_at = datetime.now()
    
    @property
    def full_name(self) -> str:
        """Retourne le nom complet de la personne"""
        return f"{self.first_name} {self.last_name}"
    
    @property
    def age(self) -> int:
        """Calcule l'âge de la personne"""
        if self.birth_date:
            try:
                birth = datetime.strptime(self.birth_date, "%Y-%m-%d")
                today = datetime.now()
                return today.year - birth.year - ((today.month, today.day) < (birth.month, birth.day))
            except:
                return None
        return None
    
    @abstractmethod
    def get_role(self) -> str:
        """Méthode abstraite pour obtenir le rôle de la personne"""
        pass
    
    def __str__(self) -> str:
        return f"{self.full_name} (ID: {self.id})"
    
    def __repr__(self) -> str:
        return f"<{self.__class__.__name__}: {self.full_name}>" 