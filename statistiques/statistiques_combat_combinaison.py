class StatistiquesCombatCombinaison :
    def __init__(self, round_resultats):
        self.round_resultats = round_resultats
        self.presences_combinaisons = {}
        self.combinaisons_gagnantes = {}
        self.pourcentages_finaux = {}

    def calculer_pourcentage(self):
        self.__compter_presences_pour_combinaisons()
        self.__compter_combien_gagnants_chaque_combinaison()
        self.__calculer_pourcentages_combinaisons_gagnantes()
        return self.pourcentages_finaux

    def __compter_presences_pour_combinaisons(self):
        comptages_toutes_combinaisons = []
        for round_resultat in self.round_resultats : 
            for nom_joueur in round_resultat.combinaison_par_joueur:
                combinaison = round_resultat.combinaison_par_joueur[nom_joueur]
                type_combinaison = type(combinaison).__name__
                if (type_combinaison in comptages_toutes_combinaisons) == False:
                    comptages_toutes_combinaisons.append(type_combinaison)
                    if (type_combinaison in self.presences_combinaisons) == False :
                        self.presences_combinaisons[type_combinaison] = 0
                    self.presences_combinaisons[type_combinaison] += 1
            comptages_toutes_combinaisons = []

    def __compter_combien_gagnants_chaque_combinaison(self): 
        for round_resultat in self.round_resultats : 
            nom_combinaison = type(round_resultat.meilleure_combinaison[0]).__name__
            if (nom_combinaison in self.combinaisons_gagnantes) == False : 
                self.combinaisons_gagnantes[nom_combinaison] = 0
            self.combinaisons_gagnantes[nom_combinaison] += 1 

    def __calculer_pourcentages_combinaisons_gagnantes(self): 
        for nom_combinaison in self.presences_combinaisons : 
            nombre_victoire = 0
            if (nom_combinaison in self.combinaisons_gagnantes):
                nombre_victoire = self.combinaisons_gagnantes[nom_combinaison]
            self.pourcentages_finaux[nom_combinaison] = nombre_victoire / self.presences_combinaisons[nom_combinaison]