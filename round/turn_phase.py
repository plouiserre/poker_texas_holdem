from round.phase_resultat.turn_resultat import TurnResultat


class TurnPhase: 
    def __init__(self, table):
        self.carte_turn = None
        self.carte_brulee = None
        self.table = table

    def enclencher_turn_et_recuperer_donnees(self):
        self.__bruler_une_carte()
        self.__piocher_turn()
        turn_result = TurnResultat.creer(self.table.joueurs, self.carte_turn, self.carte_brulee)
        return turn_result

    def __piocher_turn(self):
        self.carte_turn = self.table.retourner_carte_turn()
        cartes = [self.carte_turn]
        self.table.affecter_carte_a_tous_les_joueurs(cartes)

    def __bruler_une_carte(self):
        self.carte_brulee = self.table.bruler_carte()