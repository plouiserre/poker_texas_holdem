from round.round import Round
from tirage.piocher_plusieurs_cartes import PiocherPlusieursCartes

class Partie : 
    def __init__(self):
        self.joueurs = []
        self.nombre_round = 0
        self.round_resultats = []

    def ajouter_joueur(self, nom_joueur):
        self.joueurs.append(nom_joueur)

    def definit_nombre_round(self, nombre_round):
        self.nombre_round = nombre_round

    def lancer_la_partie(self):
        for _ in range(self.nombre_round):
            piocher_plusieurs_cartes = PiocherPlusieursCartes()
            round = Round(self.joueurs, piocher_plusieurs_cartes)
            round_resultat = round.lancer_round()
            self.round_resultats.append(round_resultat)
        return self.round_resultats