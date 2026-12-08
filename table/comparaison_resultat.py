class ComparaisonResultat : 
    def __init__(self, gagnants, meilleure_combinaison):
        self.gagnants = gagnants
        self.meilleure_combinaison = meilleure_combinaison

    @staticmethod
    def Create(gagnants, meilleure_combinaison): 
        return ComparaisonResultat(gagnants, meilleure_combinaison)