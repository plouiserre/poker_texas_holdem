from carte import Carte, CouleurCarte, ValeurCarte
from tirage.piocher_carte import PiocherCarte

class PiocherPlusieursCartes:
    def __init__(self):
        self.deck_cartes = self.__construire_deck_cartes()
        self.piocher_carte = PiocherCarte()
        self.cartes_piochees = []
    
    def piocher_une_carte(self):
        carte_pioche = self.piocher_carte.tirer_une_carte(self.deck_cartes)
        self.deck_cartes.remove(carte_pioche)
        self.cartes_piochees.append(carte_pioche)
        return carte_pioche
    
    def avoir_toutes_les_cartes_piochees(self):
        return self.cartes_piochees
    
    def avoir_cartes_deck(self):
        return self.deck_cartes
    
    def __construire_deck_cartes(self):
            toutes_les_cartes = []
            for valeur_carte in ValeurCarte:
                if valeur_carte == ValeurCarte.INDEFINI : 
                    continue 
                for couleur_carte in CouleurCarte : 
                    if couleur_carte == CouleurCarte.INDEFINI :
                        continue
                    carte = Carte(valeur_carte, couleur_carte)
                    toutes_les_cartes.append(carte)
            return toutes_les_cartes