from carte import Carte
from round.pre_flop_phase import PreFlopPhase
from table.table import Table
from tirage.piocher_plusieurs_cartes import PiocherPlusieursCartes
from tests.fake_piocher_carte import FakePiocherCarte

def test_initier_declencher_preflop_verifier_resultats_avec_tirage_aléatoire():
    (PreFlopTest(PiocherPlusieursCartes())
        .ajouter_joueur("Albert Einstein")
        .ajouter_joueur("Marie Curie")
        .ajouter_joueur("Allan Turing")
        .ajouter_joueur("Margaret Hamilton")
        .declencher_pre_flop_phase_et_recuperer_donnees()
        .verifier_cartes_uniques()
        .verifier_joueurs_ont_cartes_recues("Albert Einstein")
        .verifier_joueurs_ont_cartes_recues("Marie Curie")
        .verifier_joueurs_ont_cartes_recues("Allan Turing")
        .verifier_joueurs_ont_cartes_recues("Margaret Hamilton")) 
    
def test_initier_declencher_preflop_verifier_resultats_avec_tirage_deterministe():
    fake_cartes  = ["7♣", "K♥", "J♣", "10♥", "K♣", "2♥", "A♥", "A♦"] 
    (PreFlopTest(FakePiocherCarte(fake_cartes))
        .ajouter_joueur("Albert Einstein")
        .ajouter_joueur("Marie Curie")
        .ajouter_joueur("Allan Turing")
        .ajouter_joueur("Margaret Hamilton")
        .declencher_pre_flop_phase_et_recuperer_donnees()
        .verifier_cartes_uniques()
        .verifier_joueurs_ont_cartes_recues("Albert Einstein")
        .verifier_joueurs_ont_cartes_recues("Marie Curie")
        .verifier_joueurs_ont_cartes_recues("Allan Turing")
        .verifier_joueurs_ont_cartes_recues("Margaret Hamilton")
        .verifier_joueur_a_ses_cartes("Albert Einstein", ["7♣", "K♣"])
        .verifier_joueur_a_ses_cartes("Marie Curie", ["K♥", "2♥"])
        .verifier_joueur_a_ses_cartes("Allan Turing", ["J♣", "A♥"])
        .verifier_joueur_a_ses_cartes("Margaret Hamilton", ["10♥", "A♦"])) 


class PreFlopTest():
    def __init__(self, piocher_plusieurs_cartes):
        self.joueurs = []
        self.piocher_plusieurs_cartes = piocher_plusieurs_cartes
        self.table = Table(self.piocher_plusieurs_cartes)
        self.preflop_donnees = None
        
    def ajouter_joueur(self, nom_joueur):
        self.joueurs.append(nom_joueur)
        return self

    def declencher_pre_flop_phase_et_recuperer_donnees(self):
        self.pre_flop_phase = PreFlopPhase(self.joueurs, self.table)
        self.preflop_donnees = self.pre_flop_phase.enclencher_preflop_et_recuperer_donnees()
        return self

    def verifier_cartes_uniques(self):
        toutes_les_cartes = []
        for nom_joueur in self.table.joueurs : 
            for carte in self.table.joueurs[nom_joueur]:
                toutes_les_cartes.append(carte)
        cartes_pioches_un_seul_exemplaire = set(toutes_les_cartes)
        assert (len(toutes_les_cartes) == len(cartes_pioches_un_seul_exemplaire))
        return self

    def verifier_joueurs_ont_cartes_recues(self, nom_joueur):
        assert(len(self.preflop_donnees.joueurs[nom_joueur]) == 2)
        return self

    def verifier_joueur_a_ses_cartes(self, nom_joueur, cartes_attendues): 
        is_ok = True
        for idx, carte_attendu_chiffre in enumerate(cartes_attendues):
            carte_attendu = Carte.parse(carte_attendu_chiffre)
            carte = self.preflop_donnees.joueurs[nom_joueur][idx]
            if carte.valeur != carte_attendu.valeur or carte.couleur != carte_attendu.couleur : 
                is_ok = False
                break
        assert(is_ok == True)
        return self