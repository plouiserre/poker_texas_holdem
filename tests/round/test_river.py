from carte import Carte, CouleurCarte, ValeurCarte
from round.river_phase import RiverPhase
from table.table import Table
from tests.fake_piocher_carte import FakePiocherCarte
from tirage.piocher_plusieurs_cartes import PiocherPlusieursCartes

def test_river_avec_4_joueurs_ou_cartes_retournees_aleatoires():
    (RiverTest(PiocherPlusieursCartes())
        .ajouter_joueur("Albert Einstein")
        .ajouter_joueur("Marie Curie")
        .ajouter_joueur("Allan Turing")
        .ajouter_joueur("Margaret Hamilton")
        .ajouter_carte_preflop_pour_joueur("Albert Einstein", "A♠")
        .ajouter_carte_preflop_pour_joueur("Marie Curie", "K♣")
        .ajouter_carte_preflop_pour_joueur("Allan Turing", "Q♥")
        .ajouter_carte_preflop_pour_joueur("Margaret Hamilton", "J♦")
        .ajouter_carte_preflop_pour_joueur("Albert Einstein", "10♣")
        .ajouter_carte_preflop_pour_joueur("Marie Curie", "9♦")
        .ajouter_carte_preflop_pour_joueur("Allan Turing", "8♥")
        .ajouter_carte_preflop_pour_joueur("Margaret Hamilton", "7♠")
        .bruler_carte("6♣")
        .cartes_retournees_pendant_flop(["5♥", "4♦", "3♣"])
        .bruler_carte("2♠")
        .carte_retournee_pendant_turn("A♦")
        .retirer_cartes_deck(["A♠", "K♣", "Q♥", "J♦", "10♣", "9♦", "8♥", "7♠", "6♣", "5♥", "4♦", "3♣", "2♠", "A♦"])
        .declencher_river_phase_et_recuperer_donnees()
        .verifier_cartes_uniques()
        .verifier_une_carte_brulee()
        .verifier_carte_retournee_pendant_river()
        .verifier_joueur_a_sept_cartes_a_sa_disposition("Albert Einstein")
        .verifier_joueur_a_sept_cartes_a_sa_disposition("Marie Curie")
        .verifier_joueur_a_sept_cartes_a_sa_disposition("Allan Turing")
        .verifier_joueur_a_sept_cartes_a_sa_disposition("Margaret Hamilton")) 
    
def test_river_avec_4_joueurs_ou_cartes_retournees_deterministes():
    fake_cards = ["K♦", "Q♦"]
    (RiverTest(FakePiocherCarte(fake_cards))
        .ajouter_joueur("Albert Einstein")
        .ajouter_joueur("Marie Curie")
        .ajouter_joueur("Allan Turing")
        .ajouter_joueur("Margaret Hamilton")
        .ajouter_carte_preflop_pour_joueur("Albert Einstein", "A♠")
        .ajouter_carte_preflop_pour_joueur("Marie Curie", "K♣")
        .ajouter_carte_preflop_pour_joueur("Allan Turing", "Q♥")
        .ajouter_carte_preflop_pour_joueur("Margaret Hamilton", "J♦")
        .ajouter_carte_preflop_pour_joueur("Albert Einstein", "10♣")
        .ajouter_carte_preflop_pour_joueur("Marie Curie", "9♦")
        .ajouter_carte_preflop_pour_joueur("Allan Turing", "8♥")
        .ajouter_carte_preflop_pour_joueur("Margaret Hamilton", "7♠")
        .bruler_carte("2♥")
        .cartes_retournees_pendant_flop(["A♥", "Q♠", "8♠"])
        .bruler_carte("2♦")
        .carte_retournee_pendant_turn("A♣")
        .declencher_river_phase_et_recuperer_donnees()
        .verifier_cartes_uniques()
        .verifier_une_carte_brulee()
        .verifier_carte_retournee_pendant_river()
        .verifier_joueur_a_sept_cartes_a_sa_disposition("Albert Einstein")
        .verifier_joueur_a_sept_cartes_a_sa_disposition("Marie Curie")
        .verifier_joueur_a_sept_cartes_a_sa_disposition("Allan Turing")
        .verifier_joueur_a_sept_cartes_a_sa_disposition("Margaret Hamilton")
        .verifier_joueur_a_ses_cartes("Albert Einstein", ["A♠", "10♣","A♥", "Q♠", "8♠", "A♣", "Q♦"])
        .verifier_joueur_a_ses_cartes("Marie Curie", ["K♣", "9♦","A♥", "Q♠", "8♠", "A♣", "Q♦"])
        .verifier_joueur_a_ses_cartes("Allan Turing", ["Q♥", "8♥","A♥", "Q♠", "8♠", "A♣", "Q♦"])
        .verifier_joueur_a_ses_cartes("Margaret Hamilton", ["J♦", "7♠","A♥", "Q♠", "8♠", "A♣", "Q♦"])) 


class RiverTest():
    def __init__(self, piocher_plusieurs_cartes):
        self.piocher_plusieurs_cartes = piocher_plusieurs_cartes
        self.table = Table(self.piocher_plusieurs_cartes)
        self.cartes_brulees = []
        self.cartes_donnees = []
        self.cartes_flop = []
        self.carte_turn = None
        self.river_phase = RiverPhase(self.table)
        self.river_resultat = None

    def ajouter_joueur(self, nom_joueur):
        self.table.ajouter_joueur(nom_joueur)
        return self
    
    def ajouter_carte_preflop_pour_joueur(self, nom_joueur, carte_chiffre):
        carte = Carte.parse(carte_chiffre)
        self.table.affecter_carte_au_joueur(nom_joueur, carte)
        self.cartes_donnees.append(carte)
        return self

    def bruler_carte(self, carte_determine):
        self.cartes_brulees.append(carte_determine)
        return self

    def cartes_retournees_pendant_flop(self, cartes_chiffres): 
        cartes = []
        for carte_chiffre in cartes_chiffres : 
            cartes.append(Carte.parse(carte_chiffre))
        self.table.affecter_carte_a_tous_les_joueurs(cartes)
        for carte in cartes : 
            self.cartes_flop.append(carte)
        return self

    def carte_retournee_pendant_turn(self, carte_retournee_chiffree):
        self.carte_turn = Carte.parse(carte_retournee_chiffree)
        self.table.affecter_carte_a_tous_les_joueurs([self.carte_turn])
        return self
        
    def retirer_cartes_deck(self, cartes_chiffres): 
        for carte_chiffre in cartes_chiffres : 
            carte = Carte.parse(carte_chiffre)
            self.piocher_plusieurs_cartes.deck_cartes.remove(carte)
        return self

    def declencher_river_phase_et_recuperer_donnees(self): 
        self.river_donnees = self.river_phase.enclencher_river_et_recuperer_donnees()
        return self

    def verifier_cartes_uniques(self):
        toutes_les_cartes = []
        for carte in self.cartes_donnees:
            toutes_les_cartes.append(carte)
        for carte_brulee in self.cartes_brulees :
            toutes_les_cartes.append(carte_brulee)
        for carte_flop in self.cartes_flop : 
            toutes_les_cartes.append(carte_flop)
        toutes_les_cartes.append(self.carte_turn)
        toutes_les_cartes.append(self.river_phase.carte_brulee)
        toutes_les_cartes.append(self.river_phase.carte_river)
        cartes_pioches_un_seul_exemplaire = set(toutes_les_cartes)
        assert (len(toutes_les_cartes) == len(cartes_pioches_un_seul_exemplaire))
        return self

    def verifier_une_carte_brulee(self):
        assert(self.river_donnees.carte_brulee != Carte(ValeurCarte.INDEFINI, CouleurCarte.INDEFINI))
        return self

    def verifier_carte_retournee_pendant_river(self):
        assert(self.river_donnees.carte_river != Carte(ValeurCarte.INDEFINI, CouleurCarte.INDEFINI))
        return self

    def verifier_joueur_a_sept_cartes_a_sa_disposition(self, nom_joueur):
        assert(len(self.river_donnees.joueurs[nom_joueur]) == 7)
        return self
    
    def verifier_joueur_a_ses_cartes(self, nom_joueur, cartes_attendues): 
        is_ok = True
        for idx, carte_attendu_chiffre in enumerate(cartes_attendues):
            carte_attendu = Carte.parse(carte_attendu_chiffre)
            carte = self.river_donnees.joueurs[nom_joueur][idx]
            if carte.valeur != carte_attendu.valeur or carte.couleur != carte_attendu.couleur : 
                is_ok = False
                break
        assert(is_ok == True)
        return self