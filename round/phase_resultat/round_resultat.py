class RoundResultat : 
    def __init__(self, gagnants, meilleure_combinaison, combinaison_par_joueur):
        self.gagnants = gagnants
        self.meilleure_combinaison = meilleure_combinaison
        self.combinaison_par_joueur = combinaison_par_joueur

    @staticmethod
    def create_round_resultat(comparaison_result, combinaison_par_joueur) :
        return RoundResultat(comparaison_result.gagnants, comparaison_result.meilleure_combinaison, combinaison_par_joueur)