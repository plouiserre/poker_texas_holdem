class StatistiquesPresenceCombinaisons: 
    def __init__(self, rounds_resultats):
        self.rounds_resultats = rounds_resultats
    
    def calculer_pourcentage(self):
        self.combinaisons_presence = {}
        pourcentage_presence_combinaison_abattage = {}        
        self.total_combinaison = 0
        self.__compter_toutes_combinaisons_abattage_phase()
        for type_combinaison in self.combinaisons_presence : 
            pourcentage_presence_combinaison_abattage[type_combinaison] = self.combinaisons_presence[type_combinaison]/self.total_combinaison                    
        return pourcentage_presence_combinaison_abattage

    def __compter_toutes_combinaisons_abattage_phase(self):
        for round_resultat in self.rounds_resultats : 
            self.__count_toutes_les_figures_presentes(round_resultat)

    def __count_toutes_les_figures_presentes(self, round_resultat):
        for nom_joueur in round_resultat.combinaison_par_joueur : 
            self.total_combinaison += 1
            figure = round_resultat.combinaison_par_joueur[nom_joueur]
            type_combinaison = type(figure).__name__
            if (type_combinaison in self.combinaisons_presence) == False : 
                self.combinaisons_presence[type_combinaison] = 0
            self.combinaisons_presence[type_combinaison] += 1