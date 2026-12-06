from round.phase_resultat.flop_resultat import FlopResultat

class FlopPhase : 
    def __init__(self, table):
        self.table = table
        self.carte_brulee = None
        self.cartes_flop = []

    def enclencher_flop_et_recuperer_donnees(self):
        self.__bruler_une_carte()
        self.__piocher_flop()
        flop_result = FlopResultat.creer(self.table.joueurs, self.cartes_flop, self.carte_brulee)
        return flop_result

    def __piocher_flop(self):
        self.cartes_flop = self.table.retourner_cartes_flop()
        self.table.affecter_carte_a_tous_les_joueurs(self.cartes_flop)
        return self

    def __bruler_une_carte(self):
        self.carte_brulee = self.table.bruler_carte()