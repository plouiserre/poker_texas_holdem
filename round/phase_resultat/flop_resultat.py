from dataclasses import dataclass, field
from carte import Carte

@dataclass(frozen=True)
class FlopResultat: 
    cartes_flop : list[Carte]
    carte_brulee : Carte
    joueurs : dict[str, list[Carte]] = field(default_factory=dict)
    
    @staticmethod
    def creer(joueurs, cartes_flop, carte_brulee):
        return FlopResultat(cartes_flop, carte_brulee, joueurs)
