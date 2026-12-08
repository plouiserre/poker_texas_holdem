class IdentifierPokerCombinaison : 
    def __init__(self, combinaison, joueurs):
        self.combinaison = combinaison
        self.joueurs = joueurs
        self.combinaison_par_joueur = {} 

    def determiner_combinaison(self):
        for nom_joueur in self.joueurs : 
            joueur = self.joueurs[nom_joueur]
            combinaison = self.combinaison.detecte_meilleure_combinaison(joueur) 
            self.combinaison_par_joueur[nom_joueur] = combinaison
        return self.combinaison_par_joueur