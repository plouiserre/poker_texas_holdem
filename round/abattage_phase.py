from round.phase_resultat.round_resultat import RoundResultat
from table.compare_combinaisons import CompareCombinaisons
from table.identifier_poker_combinaison import IdentifierPokerCombinaison


class AbattagePhase : 
    def __init__(self, table, meilleure_combinaison_detecteur):
        self.table = table
        self.meilleure_combinaison_detecteur = meilleure_combinaison_detecteur

    def analyser_mains_poker_et_determiner_resultats_round(self):
        identifier_combinaison = IdentifierPokerCombinaison(self.meilleure_combinaison_detecteur, self.table.joueurs)
        combinaison_par_joueur = identifier_combinaison.determiner_combinaison()
        compare_combinaisons = CompareCombinaisons(combinaison_par_joueur)
        compare_resultats = compare_combinaisons.trouver_meilleurs_joueurs_avec_meilleure_combinaison()
        round_result = RoundResultat(compare_resultats.gagnants, compare_resultats.meilleure_combinaison, combinaison_par_joueur)
        return round_result