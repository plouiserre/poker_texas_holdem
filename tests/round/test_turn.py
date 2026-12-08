from carte import Carte, CouleurCarte, ValeurCarte
from round.turn_phase import TurnPhase
from table.table import Table
from tests.fake_piocher_carte import FakePiocherCarte
from tirage.piocher_plusieurs_cartes import PiocherPlusieursCartes

def test_turn_avec_4_joueurs_ou_cartes_retournees_aleatoires():
    (TurnTest(PiocherPlusieursCartes())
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
        .retirer_cartes_deck(["A♠", "K♣", "Q♥", "J♦", "10♣", "9♦", "8♥", "7♠", "6♣", "5♥", "4♦", "3♣"])
        .declencher_turn_phase_et_recuperer_donnees()
        .verifier_cartes_uniques()
        .verifier_une_carte_brulee()
        .verifier_carte_retournee_pendant_turn()
        .verifier_joueur_a_six_cartes_a_sa_disposition("Albert Einstein")
        .verifier_joueur_a_six_cartes_a_sa_disposition("Marie Curie")
        .verifier_joueur_a_six_cartes_a_sa_disposition("Allan Turing")
        .verifier_joueur_a_six_cartes_a_sa_disposition("Margaret Hamilton")) 
    
def test_turn_avec_4_joueurs_ou_cartes_retournees_deterministes():
    # fake_cards = ["2♥","A♥", "Q♠", "8♠"]
    fake_cards = ["2♦", "A♣"]
    (TurnTest(FakePiocherCarte(fake_cards))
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
        .declencher_turn_phase_et_recuperer_donnees()
        .verifier_cartes_uniques()
        .verifier_une_carte_brulee()
        .verifier_carte_retournee_pendant_turn()
        .verifier_joueur_a_six_cartes_a_sa_disposition("Albert Einstein")
        .verifier_joueur_a_six_cartes_a_sa_disposition("Marie Curie")
        .verifier_joueur_a_six_cartes_a_sa_disposition("Allan Turing")
        .verifier_joueur_a_six_cartes_a_sa_disposition("Margaret Hamilton")
        .verifier_joueur_a_ses_cartes("Albert Einstein", ["A♠", "10♣","A♥", "Q♠", "8♠", "A♣"])
        .verifier_joueur_a_ses_cartes("Marie Curie", ["K♣", "9♦","A♥", "Q♠", "8♠", "A♣"])
        .verifier_joueur_a_ses_cartes("Allan Turing", ["Q♥", "8♥","A♥", "Q♠", "8♠", "A♣"])
        .verifier_joueur_a_ses_cartes("Margaret Hamilton", ["J♦", "7♠","A♥", "Q♠", "8♠", "A♣"])) 


class TurnTest():
    def __init__(self, piocher_plusieurs_cartes):
        self.piocher_plusieurs_cartes = piocher_plusieurs_cartes
        self.table = Table(self.piocher_plusieurs_cartes)
        self.carte_brule = None
        self.cartes_donnees = []
        self.cartes_flop = []
        self.turn_phase = TurnPhase(self.table)
        self.turn_resultat = None

    def ajouter_joueur(self, nom_joueur):
        self.table.ajouter_joueur(nom_joueur)
        return self
    
    def ajouter_carte_preflop_pour_joueur(self, nom_joueur, carte_chiffre):
        carte = Carte.parse(carte_chiffre)
        self.table.affecter_carte_au_joueur(nom_joueur, carte)
        self.cartes_donnees.append(carte)
        return self

    def bruler_carte(self, carte_determine):
        self.carte_brulee = carte_determine
        return self

    def cartes_retournees_pendant_flop(self, cartes_chiffres): 
        cartes = []
        for carte_chiffre in cartes_chiffres : 
            cartes.append(Carte.parse(carte_chiffre))
        self.table.affecter_carte_a_tous_les_joueurs(cartes)
        for carte in cartes : 
            self.cartes_flop.append(carte)
        return self
        
    def retirer_cartes_deck(self, cartes_chiffres): 
        for carte_chiffre in cartes_chiffres : 
            carte = Carte.parse(carte_chiffre)
            self.piocher_plusieurs_cartes.deck_cartes.remove(carte)
        return self

    def declencher_turn_phase_et_recuperer_donnees(self): 
        self.turn_donnees = self.turn_phase.enclencher_turn_et_recuperer_donnees()
        return self

    def verifier_cartes_uniques(self):
        toutes_les_cartes = []
        for carte in self.cartes_donnees:
            toutes_les_cartes.append(carte)
        toutes_les_cartes.append(self.carte_brulee)
        for carte_flop in self.cartes_flop : 
            toutes_les_cartes.append(carte_flop)
        toutes_les_cartes.append(self.turn_donnees.carte_turn)
        toutes_les_cartes.append(self.turn_donnees.carte_brulee)
        cartes_pioches_un_seul_exemplaire = set(toutes_les_cartes)
        assert (len(toutes_les_cartes) == len(cartes_pioches_un_seul_exemplaire))
        return self

    def verifier_une_carte_brulee(self):
        assert(self.turn_donnees.carte_brulee != Carte(ValeurCarte.INDEFINI, CouleurCarte.INDEFINI))
        return self

    def verifier_carte_retournee_pendant_turn(self):
        assert(self.turn_donnees.carte_turn != Carte(ValeurCarte.INDEFINI, CouleurCarte.INDEFINI))
        return self

    def verifier_joueur_a_six_cartes_a_sa_disposition(self, nom_joueur):
        assert(len(self.turn_donnees.joueurs[nom_joueur]) == 6)
        return self
    
    def verifier_joueur_a_ses_cartes(self, nom_joueur, cartes_attendues): 
        is_ok = True
        for idx, carte_attendu_chiffre in enumerate(cartes_attendues):
            carte_attendu = Carte.parse(carte_attendu_chiffre)
            carte = self.turn_donnees.joueurs[nom_joueur][idx]
            if carte.valeur != carte_attendu.valeur or carte.couleur != carte_attendu.couleur : 
                is_ok = False
                break
        assert(is_ok == True)
        return self