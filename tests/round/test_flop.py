from carte import Carte, CouleurCarte, ValeurCarte
from round.flop_phase import FlopPhase
from table.table import Table
from tests.fake_piocher_carte import FakePiocherCarte
from tirage.piocher_plusieurs_cartes import PiocherPlusieursCartes

def test_flop_avec_4_joueurs_ou_cartes_retournees_aleatoires():
    (FlopTest(PiocherPlusieursCartes())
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
        .retirer_cartes_deck(["A♠", "K♣", "Q♥", "J♦", "10♣", "9♦", "8♥", "7♠"])
        .declencher_flop_phase_et_recuperer_donnees()
        .verifier_cartes_uniques()
        .verifier_une_carte_brulee()
        .verifier_trois_cartes_retournees_pendant_flop()
        .verifier_joueur_a_cinq_cartes_a_sa_disposition("Albert Einstein")
        .verifier_joueur_a_cinq_cartes_a_sa_disposition("Marie Curie")
        .verifier_joueur_a_cinq_cartes_a_sa_disposition("Allan Turing")
        .verifier_joueur_a_cinq_cartes_a_sa_disposition("Margaret Hamilton")) 
    
def test_flop_avec_4_joueurs_ou_cartes_retournees_deterministes():
    fake_cards = ["K♥","A♥", "Q♠", "8♠"]
    (FlopTest(FakePiocherCarte(fake_cards))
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
        .declencher_flop_phase_et_recuperer_donnees()
        .verifier_cartes_uniques()
        .verifier_une_carte_brulee()
        .verifier_trois_cartes_retournees_pendant_flop()
        .verifier_joueur_a_cinq_cartes_a_sa_disposition("Albert Einstein")
        .verifier_joueur_a_cinq_cartes_a_sa_disposition("Marie Curie")
        .verifier_joueur_a_cinq_cartes_a_sa_disposition("Allan Turing")
        .verifier_joueur_a_cinq_cartes_a_sa_disposition("Margaret Hamilton")
        .verifier_joueur_a_ses_cartes("Albert Einstein", ["A♠", "10♣","A♥", "Q♠", "8♠"])
        .verifier_joueur_a_ses_cartes("Marie Curie", ["K♣", "9♦","A♥", "Q♠", "8♠"])
        .verifier_joueur_a_ses_cartes("Allan Turing", ["Q♥", "8♥","A♥", "Q♠", "8♠"])
        .verifier_joueur_a_ses_cartes("Margaret Hamilton", ["J♦", "7♠","A♥", "Q♠", "8♠"])) 

class FlopTest : 
    def __init__(self, piocher_plusieurs_cartes):
        self.piocher_plusieurs_cartes = piocher_plusieurs_cartes
        self.table = Table(self.piocher_plusieurs_cartes)
        self.flop_donnees = None
        self.cartes_donnees = []

    def ajouter_joueur(self, nom_joueur):
        self.table.ajouter_joueur(nom_joueur)
        return self

    def ajouter_carte_preflop_pour_joueur(self, nom_joueur, carte_chiffre):
        carte = Carte.parse(carte_chiffre)
        self.table.affecter_carte_au_joueur(nom_joueur, carte)
        self.cartes_donnees.append(carte)
        return self

    def retirer_cartes_deck(self, cartes_chiffres): 
        for carte_chiffre in cartes_chiffres : 
            carte = Carte.parse(carte_chiffre)
            self.piocher_plusieurs_cartes.deck_cartes.remove(carte)
        return self

    def declencher_flop_phase_et_recuperer_donnees(self):
        self.flop_phase = FlopPhase(self.table)
        self.flop_donnees = self.flop_phase.enclencher_flop_et_recuperer_donnees()
        return self

    def verifier_cartes_uniques(self):
        toutes_les_cartes = []
        for carte in self.cartes_donnees:
            toutes_les_cartes.append(carte)
        for carte_flop in self.flop_phase.cartes_flop : 
            toutes_les_cartes.append(carte_flop)
        toutes_les_cartes.append(self.flop_phase.carte_brulee)
        cartes_pioches_un_seul_exemplaire = set(toutes_les_cartes)
        assert (len(toutes_les_cartes) == len(cartes_pioches_un_seul_exemplaire))
        return self

    def verifier_une_carte_brulee(self):
        assert(self.flop_donnees.carte_brulee != Carte(ValeurCarte.INDEFINI, CouleurCarte.INDEFINI))
        return self

    def verifier_trois_cartes_retournees_pendant_flop(self):
        assert(len(self.flop_donnees.cartes_flop) == 3)
        return self

    def verifier_joueur_a_cinq_cartes_a_sa_disposition(self, nom_joueur):
        assert(len(self.flop_donnees.joueurs[nom_joueur]) == 5)
        return self

    def verifier_joueur_a_ses_cartes(self, nom_joueur, cartes_attendues): 
        is_ok = True
        for idx, carte_attendu_chiffre in enumerate(cartes_attendues):
            carte_attendu = Carte.parse(carte_attendu_chiffre)
            carte = self.flop_donnees.joueurs[nom_joueur][idx]
            if carte.valeur != carte_attendu.valeur or carte.couleur != carte_attendu.couleur : 
                is_ok = False
                break
        assert(is_ok == True)
        return self