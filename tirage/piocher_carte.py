import random

class PiocherCarte: 
    def __init__(self):
        pass
    
    def tirer_une_carte(self, deck_cartes):
        idx_carte_choisie = random.randint(0, len(deck_cartes) - 1)
        card_piochee = deck_cartes[idx_carte_choisie]
        return card_piochee