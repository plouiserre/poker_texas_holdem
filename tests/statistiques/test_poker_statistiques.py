from statistiques.poker_statistiques import PokerStatistiques
from statistiques.statistiques_combat_combinaison import StatistiquesCombatCombinaison
from statistiques.statistiques_combinaisons_gagnantes import StatistiquesCombinaisonsGagnantes
from statistiques.statistiques_joueurs_gagnants import StatistiquesJoueursGagnants
from statistiques.statistiques_presence_combinaison import StatistiquesPresenceCombinaisons
from tests.dsl.dsl_combinaison import retrouver_nom_figure_a_partir_initial
from tests.dsl.dsl_joueur import retrouver_joueur
from tests.dsl.dsl_round_resultat import convertir_round_resultats_chiffres

def test_calculer_statistiques_poker():
    (StatistiquesTest()
     .ajouter_joueurs(["Albert Einstein", "Marie Curie", "Allan Turing", "Margaret Hamilton"])
     .ajouter_round_resultat("PAAR_AE:PARD-MC:CHR-AT:PAAR-MH:CHR_W:AT")
     .ajouter_round_resultat("BRDR_AE:PARA-MC:BRDR-AT:PAAR-MH:CHR_W:MC")
     .ajouter_round_resultat("PARA_AE:PARA-MC:PADR-AT:CHA-MH:CHR_W:AE")     
     .ajouter_round_resultat("QF7S_AE:PARA-MC:BRDR-AT:PAAR-MH:QF7S_W:MH")     
     .ajouter_round_resultat("FURA_AE:FUAR-MC:PARA-AT:FURA-MH:PARA_W:AT")
     .calculer_pourcentages()
     .validate_percentage("PRS|PA:0.5_CH:0.25_BR:0.1_QF:0.05_FU:0.1")
     .validate_percentage("WNS|AE:0.2_MC:0.2_AT:0.4_MH:0.2")
     .validate_percentage("WFS|PA:0.4_BR:0.2_QF:0.2_FU:0.2")
     .validate_percentage("VFF|CH:0.0_PA:0.4_BR:0.5_FU:1.0_QF:1.0"))

def test_calculer_statistiques_poker_with_two_equalities():
    (StatistiquesTest()
     .ajouter_joueurs(["Albert Einstein", "Marie Curie", "Allan Turing", "Margaret Hamilton"])
     .ajouter_round_resultat("PAAR_AE:PARD-MC:CHR-AT:PAAR-MH:CHR_W:AT")
     .ajouter_round_resultat("BRDR_AE:PARA-MC:BRDR-AT:PAAR-MH:BRDR_W:MC-MH")
     .ajouter_round_resultat("PARA_AE:PARA-MC:PADR-AT:CHA-MH:CHR_W:AE")     
     .ajouter_round_resultat("QF7S_AE:QF7S-MC:BRDR-AT:PAAR-MH:QF7S_W:AE-MH")     
     .ajouter_round_resultat("FURA_AE:FUAR-MC:PARA-AT:FURA-MH:PARA_W:AT")
     .calculer_pourcentages()
     .validate_percentage("PRS|PA:0.45_CH:0.2_BR:0.15_QF:0.1_FU:0.1")
     .validate_percentage("WNS|AE:0.3_MC:0.1_AT:0.4_MH:0.2")
     .validate_percentage("WFS|PA:0.4_BR:0.2_QF:0.2_FU:0.2")
     .validate_percentage("VFF|CH:0.0_PA:0.4_BR:0.5_FU:1.0_QF:1.0"))

def test_calculer_poker_satistiques_after_10_games():
    (StatistiquesTest()
     .ajouter_joueurs(["Albert Einstein", "Marie Curie", "Allan Turing", "Margaret Hamilton"])
     .ajouter_round_resultat("PAAR_AE:PARD-MC:CHR-AT:PAAR-MH:CHR_W:AT")
     .ajouter_round_resultat("BRDR_AE:PARA-MC:BRDR-AT:PAAR-MH:CHR_W:MC")
     .ajouter_round_resultat("PARA_AE:PARA-MC:PADR-AT:CHA-MH:CHR_W:AE")     
     .ajouter_round_resultat("QF7S_AE:PARA-MC:BRDR-AT:PAAR-MH:QF7S_W:MH")     
     .ajouter_round_resultat("FURA_AE:FUAR-MC:PARA-AT:FURA-MH:PARA_W:AT")
     .ajouter_round_resultat("2PDA6_AE:PAD6-MC:2PDA6-AT:CHD-MH:CH6_W:MC")
     .ajouter_round_resultat("CAAD_AE:CAAD-MC:BRDA-AT:PA9A-MH:PAA3_W:AE")     
     .ajouter_round_resultat("PADA_AE:PA2J-MC:CHA-AT:CHD-MH:PADA_W:MH")
     .ajouter_round_resultat("BR69_AE:PA6A-MC:PA9R-AT:BR69-MH:CHR_W:AT")
     .ajouter_round_resultat("2PDA6_AE:PAD6-MC:2PJA3-AT:CHD-MH:PAAD_W:MC")          
     .calculer_pourcentages()
     .validate_percentage("PRS|PA:0.475_CH:0.275_BR:0.1_QF:0.025_FU:0.05_CA:0.025_2P:0.05")
     .validate_percentage("WNS|AE:0.2_MC:0.3_AT:0.3_MH:0.2")
     .validate_percentage("WFS|PA:0.3_BR:0.2_2P:0.2_QF:0.1_FU:0.1_CA:0.1")
     .validate_percentage("VFF|CH:0.0_PA:0.3_2P:1.0_BR:0.5_FU:1.0_CA:1.0_QF:1.0"))


class StatistiquesTest():
    def __init__(self):
        self.joueurs = []
        self.tous_resultats_rounds = []
        self.rounds_resultats = []

    def ajouter_joueurs(self, nom_joueurs):
        for nom_joueur in nom_joueurs : 
            self.joueurs.append(nom_joueur)
        return self 

    def ajouter_round_resultat(self, round_resultat_chiffre):
        round_resultat = convertir_round_resultats_chiffres(round_resultat_chiffre)
        self.rounds_resultats.append(round_resultat)
        return self

    def calculer_pourcentages(self):
        statistiques = PokerStatistiques(StatistiquesPresenceCombinaisons(self.rounds_resultats), StatistiquesJoueursGagnants(self.rounds_resultats), StatistiquesCombinaisonsGagnantes(self.rounds_resultats), StatistiquesCombatCombinaison(self.rounds_resultats))
        self.statistiques_resultats = statistiques.calculer_toutes_statistiques()
        return self

    def validate_percentage(self, datas_chiffres):
        toutes_les_donnees = datas_chiffres.split("|")
        if toutes_les_donnees[0] == "PRS":
            self.__valider_tous_les_pourcentages_calcules(toutes_les_donnees[1], self.statistiques_resultats.pourcentage_presence_combinaison_abattage, "combinaison")
        elif toutes_les_donnees[0] == "WNS":
            self.__valider_tous_les_pourcentages_calcules(toutes_les_donnees[1], self.statistiques_resultats.pourcentage_joueurs_gagnant_abattage, "joueur")
        elif toutes_les_donnees[0] == "WFS":
            self.__valider_tous_les_pourcentages_calcules(toutes_les_donnees[1], self.statistiques_resultats.pourcentage_combinaison_gagnante_abattage, "combinaison")
        elif toutes_les_donnees[0] == "VFF":
            self.__valider_tous_les_pourcentages_calcules(toutes_les_donnees[1], self.statistiques_resultats.pourcentage_combat_combinaison_abattage, "combinaison")
        return self

    def __valider_tous_les_pourcentages_calcules(self, pourcentages_chiffres_a_valider, statistiques_calcules, type_cle):
        tous_pourcentages_chiffres = pourcentages_chiffres_a_valider.split("_")        
        for pourcentage_chiffre in tous_pourcentages_chiffres : 
            donnees_pourcentage_chiffre = pourcentage_chiffre.split(":")
            cle_statistiques_calcules = self.__retrouver_cle_statistiques_calcules(type_cle, donnees_pourcentage_chiffre[0])
            donnees_pourcentage_calcules = str(statistiques_calcules[cle_statistiques_calcules])
            donnees_pourcentage_attentdu = donnees_pourcentage_chiffre[1]
            assert(donnees_pourcentage_calcules == donnees_pourcentage_attentdu)

    def __retrouver_cle_statistiques_calcules(self, type_cle, cle_pourcentage_chiffre): 
        if type_cle == "combinaison":
            return retrouver_nom_figure_a_partir_initial(cle_pourcentage_chiffre)
        else :
            return retrouver_joueur(cle_pourcentage_chiffre)