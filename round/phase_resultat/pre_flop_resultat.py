from dataclasses import dataclass, field
from carte import Carte

@dataclass(frozen=True)
class PreFlopResultat: 
    joueurs : dict[str, list[Carte]] = field(default_factory=dict)

    @staticmethod
    def creer(joueurs):
        return PreFlopResultat(joueurs)
