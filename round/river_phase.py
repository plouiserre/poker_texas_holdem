from round.phase_resultat.river_resultat import RiverResultat

class RiverPhase: 
    def __init__(self, table):
        self.carte_river = None
        self.carte_brulee = None
        self.table = table

    def enclencher_river_et_recuperer_donnees(self):
        self.__bruler_une_carte()
        self.__piocher_river()
        river_result = RiverResultat.creer(self.table.joueurs, self.carte_river, self.carte_brulee)
        return river_result

    def __piocher_river(self):
        self.carte_river = self.table.retourner_carte_river()
        cartes = [self.carte_river]
        self.table.affecter_carte_a_tous_les_joueurs(cartes)

    def __bruler_une_carte(self):
        self.carte_brulee = self.table.bruler_carte()