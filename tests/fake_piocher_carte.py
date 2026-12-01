from carte import Carte

class FakePiocherCarte:
    def __init__(self, cartes_fake):
        self.cartes_fake = cartes_fake
    
    def piocher_une_carte(self):
        carte_pioche_fake = self.cartes_fake.pop(0)
        carte_choisie = Carte.parse(carte_pioche_fake)
        return carte_choisie