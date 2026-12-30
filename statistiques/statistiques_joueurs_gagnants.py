class StatistiquesJoueursGagnants:
    def __init__(self, round_resultats):
        self.round_resultats = round_resultats

    def calculer_pourcentage(self):
        self.gagnants_abattage = {}
        self.total_rounds = 0
        pourcentage_joueurs_gagnant_abattage = {}
        for round_resultat in self.round_resultats :             
            self.__ajouter_gagnant_pendant_comptage(round_resultat)
        for gagnant in self.gagnants_abattage :
            pourcentage_joueurs_gagnant_abattage[gagnant] = self.gagnants_abattage[gagnant]/self.total_rounds
        return pourcentage_joueurs_gagnant_abattage

    def __ajouter_gagnant_pendant_comptage(self, round_resultat):
        self.total_rounds += 1                    
        for gagnant in round_resultat.gagnants :
            if (gagnant in self.gagnants_abattage) == False : 
                self.gagnants_abattage[gagnant] = 0
            self.gagnants_abattage[gagnant] += 1 / len(round_resultat.gagnants)