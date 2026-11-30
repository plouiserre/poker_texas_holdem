from carte import Carte, CouleurCarte, ValeurCarte
from tirage.piocher_carte import PiocherCarte

def test_tirer_une_carte_une_fois():
    (TirageSimpleTest()
        .tirer_une_carte()
        .verifier_carte_valeur_couleur())
    
def test_tirer_une_carte_deux_cents_fois():
    i = 0
    while i < 200 : 
        (TirageSimpleTest()
            .tirer_une_carte()
            .verifier_carte_valeur_couleur())
        i+= 1    
    
class TirageSimpleTest:
    def __init__(self):
        self.carte_tire = Carte(ValeurCarte.INDEFINI, CouleurCarte.INDEFINI)
        self.piocher_carte = PiocherCarte()
        self.cartes_deck = self.__construire_deck_cartes()
    
    def tirer_une_carte(self):
        self.carte_tire = self.piocher_carte.tirer_une_carte(self.cartes_deck)
        return self
    
    def verifier_carte_valeur_couleur(self):
        self.carte_tire = self.carte_tire.couleur != CouleurCarte.INDEFINI and self.carte_tire.valeur != ValeurCarte.INDEFINI
        assert(self.carte_tire == True)
        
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