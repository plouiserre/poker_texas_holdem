class StatistiquesResultat : 
    def __init__(self, pourcentage_presence_combinaison_abattage, pourcentage_joueurs_gagnant_abattage, pourcentage_combinaison_gagnante_abattage, pourcentage_combat_combinaison_abattage):
        self.pourcentage_presence_combinaison_abattage = pourcentage_presence_combinaison_abattage
        self.pourcentage_joueurs_gagnant_abattage = pourcentage_joueurs_gagnant_abattage
        self.pourcentage_combinaison_gagnante_abattage = pourcentage_combinaison_gagnante_abattage    
        self.pourcentage_combat_combinaison_abattage = pourcentage_combat_combinaison_abattage

    @staticmethod
    def create_statistique_result(pourcentage_presence_combinaison_abattage, pourcentage_joueurs_gagnant_abattage, pourcentage_combinaison_gagnante_abattage, pourcentage_combat_combinaison_abattage):
        return StatistiquesResultat(pourcentage_presence_combinaison_abattage, pourcentage_joueurs_gagnant_abattage, pourcentage_combinaison_gagnante_abattage, pourcentage_combat_combinaison_abattage)