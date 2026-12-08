from dataclasses import dataclass, field
from carte import Carte

@dataclass(frozen=True)
class RiverResultat: 
    carte_river : Carte
    carte_brulee : Carte
    joueurs : dict[str, list[Carte]] = field(default_factory=dict)
    
    @staticmethod
    def creer(joueurs, carte_river, carte_brulee):
        return RiverResultat(carte_river, carte_brulee, joueurs)
