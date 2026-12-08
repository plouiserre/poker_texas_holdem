from dataclasses import dataclass, field
from carte import Carte

@dataclass(frozen=True)
class TurnResultat: 
    carte_turn : Carte
    carte_brulee : Carte
    joueurs : dict[str, list[Carte]] = field(default_factory=dict)
    
    @staticmethod
    def creer(joueurs, carte_turn, carte_brulee):
        return TurnResultat(carte_turn, carte_brulee, joueurs)
