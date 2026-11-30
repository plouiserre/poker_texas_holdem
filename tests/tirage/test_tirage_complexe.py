from tirage.piocher_plusieurs_cartes import PiocherPlusieursCartes

def test_pioche_une_carte():
    (PiocherPlusieursCartesTest()
     .piocher_une_carte()
     .avoir_toutes_les_cartes_piochees()
     .valider_nombre_cartes_piochees(1))
        
def test_piochees_seize_cartes():
    i = 0
    while i < 200 :
        (PiocherPlusieursCartesTest()
            .piocher_une_carte()
            .piocher_une_carte()
            .piocher_une_carte()
            .piocher_une_carte()
            .piocher_une_carte()
            .piocher_une_carte()
            .piocher_une_carte()
            .piocher_une_carte()
            .piocher_une_carte()
            .piocher_une_carte()
            .piocher_une_carte()
            .piocher_une_carte()
            .piocher_une_carte()
            .piocher_une_carte()
            .piocher_une_carte()
            .piocher_une_carte()
            .avoir_toutes_les_cartes_piochees()
            .valider_nombre_cartes_piochees(16)
            .valider_cartes_piochees_uniques()
            .valider_cartes_piochees_retirer_deck())
        i += 1
    
class PiocherPlusieursCartesTest():
    def __init__(self):
        self.piocher_plusieurs_cartes = PiocherPlusieursCartes()
        self.cartes_piochees = []
    
    def piocher_une_carte(self):
        self.piocher_plusieurs_cartes.piocher_une_carte()
        return self
    
    def avoir_toutes_les_cartes_piochees(self):
        self.cartes_piochees = self.piocher_plusieurs_cartes.avoir_toutes_les_cartes_piochees()
        return self
    
    def valider_nombre_cartes_piochees(self, nombre_a_valider):
        assert(len(self.cartes_piochees) == nombre_a_valider)
        return self
    
    def valider_cartes_piochees_uniques(self):
        cartes_piochees_uniques = set(self.cartes_piochees)
        assert (len(self.cartes_piochees) == len(cartes_piochees_uniques))
        return self
    
    def valider_cartes_piochees_retirer_deck(self):
        cartes_deck = self.piocher_plusieurs_cartes.avoir_cartes_deck()
        unique = True 
        for carte_piochee in self.cartes_piochees : 
            for carte_deck in cartes_deck : 
                if carte_piochee.couleur == carte_deck.couleur and carte_piochee.valeur == carte_deck.valeur :
                    unique = False
                    break
        assert(unique == True)
        return self