class StatistiquesCombinaisonsGagnantes : 
    def __init__(self, round_resultats):
        self.round_resultats = round_resultats
        self.combinaison_gagnantes_abattages_phase = {}

    def calculer_pourcentage(self):
        pourcentage_figure_gagnante_abattage = {}
        self.total_round = 0
        for round_resultat in self.round_resultats : 
            self.__compter_combinaison_durant_abattage_phase(round_resultat)
        for type_combinaison in self.combinaison_gagnantes_abattages_phase : 
            pourcentage_figure_gagnante_abattage[type_combinaison] = self.combinaison_gagnantes_abattages_phase[type_combinaison]/self.total_round
        return pourcentage_figure_gagnante_abattage

    def __compter_combinaison_durant_abattage_phase(self, round):
        self.__compter_combinaison_joueur(round, self.combinaison_gagnantes_abattages_phase)

    def __compter_combinaison_joueur(self, joueur_combinaison, toutes_combinaisons):
        self.total_round += 1
        combinaison_gagnantes = joueur_combinaison.meilleure_combinaison
        type_combinaison = type(combinaison_gagnantes[0]).__name__
        if (type_combinaison in toutes_combinaisons) == False : 
            toutes_combinaisons[type_combinaison] = 0
        toutes_combinaisons[type_combinaison] += 1