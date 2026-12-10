from carte import Carte, ValeurCarte
from combinaison.brelan import Brelan
from combinaison.double_paire import DoublePaire
from combinaison.full import Full
from combinaison.paire import Paire
from round.round import Round
from tests.fake_piocher_carte import FakePiocherCarte
from tirage.piocher_plusieurs_cartes import PiocherPlusieursCartes

def test_round_random_avec_quatre_joueurs():
    (RoundTest(PiocherPlusieursCartes())
        .ajouter_joueur("Albert Einstein")
        .ajouter_joueur("Marie Curie")
        .ajouter_joueur("Allan Turing")
        .ajouter_joueur("Margaret Hamilton")
        .lancer_round()
        .verifier_gagnant_present()
        .verifier_figure_presente()
        .verifier_combinaison_par_joueur_trouve())

def test_round_deterministes_avec_quatre_joueurs():
    fausses_cartes = ["A♠","K♣","Q♥","J♦","4♥","3♠","2♣","A♦","K♥","10♥","6♦", "4♠", "10♣","Q♦","7♥","Q♣"]
    (RoundTest(FakePiocherCarte(fausses_cartes))
            .ajouter_joueur("Albert Einstein")
            .ajouter_joueur("Marie Curie")
            .ajouter_joueur("Allan Turing")
            .ajouter_joueur("Margaret Hamilton")
            .lancer_round()
            .verifier_gagnant_present()
            .verifier_figure_presente()
            .verifier_combinaison_par_joueur_trouve()
            .valider_combinaison_gagnante(Brelan(ValeurCarte.DAME, ValeurCarte.DIX))
            .verifier_combinaison_joueur("Albert Einstein", DoublePaire(ValeurCarte.DAME, ValeurCarte.QUATRE, ValeurCarte.AS))
            .verifier_combinaison_joueur("Marie Curie", Paire(ValeurCarte.DAME,ValeurCarte.ROI))
            .verifier_combinaison_joueur("Allan Turing", Brelan(ValeurCarte.DAME, ValeurCarte.DIX))
            .verifier_combinaison_joueur("Margaret Hamilton", Paire(ValeurCarte.DAME,ValeurCarte.AS))
            .valider_gagnant("Allan Turing"))

class RoundTest():
    def __init__(self, piochage):
        self.resultat = None
        self.joueurs = []
        self.piochage = piochage

    def ajouter_joueur(self, nom_joueur):
        self.joueurs.append(nom_joueur)
        return self

    def lancer_round(self):
        round = Round(self.joueurs, self.piochage)
        self.resultat = round.lancer_round()
        return self

    def verifier_gagnant_present(self):
        assert((self.resultat.gagnants != None) == True)
        return self

    def verifier_figure_presente(self):
        assert((self.resultat.meilleure_combinaison != None) == True)
        return self

    def verifier_combinaison_par_joueur_trouve(self):
        assert((len(self.resultat.combinaison_par_joueur) > 0) == True)
        return self

    def verifier_combinaison_joueur(self, nom_joueur, combinaison):
        assert(self.resultat.combinaison_par_joueur[nom_joueur] == combinaison)
        return self

    def valider_gagnant(self, nom_joueur):
        assert(self.resultat.gagnants[0] == nom_joueur)
        return self

    def valider_combinaison_gagnante(self, combinaison_gagnante):
        assert(self.resultat.meilleure_combinaison[0] == combinaison_gagnante)
        return self