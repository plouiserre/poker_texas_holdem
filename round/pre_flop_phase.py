from round.phase_resultat.pre_flop_resultat import PreFlopResultat

class PreFlopPhase : 
    def __init__(self, joueurs, table):
        self.joueurs = joueurs
        self.table = table

    def enclencher_preflop_et_recuperer_donnees(self):
        self.__ajouter_tous_joueurs()
        self.__chaque_joueur_pioche_deux_cartes()
        pre_flop_resultats = PreFlopResultat.creer(self.table.joueurs)
        return pre_flop_resultats

    def __ajouter_tous_joueurs(self):
        for joueur in self.joueurs :
            self.table.ajouter_joueur(joueur)

    def __chaque_joueur_pioche_deux_cartes(self):
        self.__chaque_joueur_pioche_sa_premiere_carte()
        self.__chaque_joueur_pioche_sa_seconde_carte()

    def __chaque_joueur_pioche_sa_premiere_carte(self):
        for joueur in self.joueurs : 
            self.table.piocher_une_carte(joueur)

    def __chaque_joueur_pioche_sa_seconde_carte(self):
            for joueur in self.joueurs : 
                self.table.piocher_une_carte(joueur)