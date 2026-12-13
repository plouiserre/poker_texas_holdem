from statistiques.statistiques_resultats import StatistiquesResultat

class PokerStatistiques : 
    def __init__(self, statistiques_presence_combinaison , statistiques_joueurs_gagnant, statistiques_combinaison_gagnante, statistiques_combat_combinaison):
        self.statistiques_presence_combinaison = statistiques_presence_combinaison
        self.statistiques_joueurs_gagnant = statistiques_joueurs_gagnant
        self.statistiques_combinaison_gagnante = statistiques_combinaison_gagnante
        self.statistiques_combat_combinaison = statistiques_combat_combinaison
        self.pourcentage_presence_combinaison_abattage = {}
        self.pourcentage_joueurs_gagnant_abattage = {}
        self.pourcentage_combinaison_gagnante_abattage = {}
        self.pourcentage_combat_combinaison_abattage = {}
        self.total_figure = 0

    def calculer_toutes_statistiques(self):      
        self.pourcentage_presence_combinaison_abattage = self.statistiques_presence_combinaison.calculer_pourcentage()
        self.pourcentage_joueurs_gagnant_abattage = self.statistiques_joueurs_gagnant.calculer_pourcentage()
        self.pourcentage_combinaison_gagnante_abattage = self.statistiques_combinaison_gagnante.calculer_pourcentage()
        self.pourcentage_combat_combinaison_abattage = self.statistiques_combat_combinaison.calculer_pourcentage()
        return StatistiquesResultat(self.pourcentage_presence_combinaison_abattage, self.pourcentage_joueurs_gagnant_abattage, self.pourcentage_combinaison_gagnante_abattage, self.pourcentage_combat_combinaison_abattage)
