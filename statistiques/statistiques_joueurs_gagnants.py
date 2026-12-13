class StatistiquesJoueursGagnants:
    def __init__(self, round_resultats):
        self.round_resultats = round_resultats

    def calculer_pourcentage(self):
        self.gagnants_abattage = {}
        self.total_rounds = 0
        pourcentage_joueurs_gagnant_abattage = {}
        for round_resultat in self.round_resultats :             
            self.__ajouter_gagnant_pendant_comptage(round_resultat, self.gagnants_abattage)
        for gagnant in self.gagnants_abattage :
            pourcentage_joueurs_gagnant_abattage[gagnant] = self.gagnants_abattage[gagnant]/self.total_rounds
        return pourcentage_joueurs_gagnant_abattage

    def __ajouter_gagnant_pendant_comptage(self, round_resultat, comptage_gagnants):
        self.total_rounds += 1                    
        for gagnant in round_resultat.gagnants :
            if (gagnant in comptage_gagnants) == False : 
                comptage_gagnants[gagnant] = 0
            comptage_gagnants[gagnant] += 1