from carte import Carte, ValeurCarte
from combinaison.brelan import Brelan
from combinaison.double_paire import DoublePaire
from combinaison.full import Full
from combinaison.paire import Paire
from detecteur.carre_detecteur import CarreDetecteur
from detecteur.brelan_detecteur import BrelanDetecteur
from detecteur.carte_haute_detecteur import CarteHauteDetecteur
from detecteur.couleur_detecteur import CouleurDetecteur
from detecteur.double_paire_detecteur import DoublePairDetecteur
from detecteur.full_detecteur import DetecteurFull
from detecteur.paire_detecteur import PaireDetecteur
from detecteur.quinte_flush_detecteur import QuinteFlushDetecteur
from detecteur.suite_detecteur import SuiteDetecteur
from detecteur.meilleure_combinaison_detecteur import MeilleureCombinaisonDetecteur
from manipuler_cartes import ManipulerCartes
from round.abattage_phase import AbattagePhase
from table.table import Table
from tirage.piocher_plusieurs_cartes import PiocherPlusieursCartes

def test_abattage_phase_avec_4_joueurs_premier_round():
    (AbattageTest()
        .ajouter_joueur("Albert Einstein")
        .ajouter_joueur("Marie Curie")
        .ajouter_joueur("Allan Turing")
        .ajouter_joueur("Margaret Hamilton")
        .ajouter_carte("Albert Einstein", ["A♠", "10♣","A♥", "Q♠", "8♠", "A♣", "Q♦"])
        .ajouter_carte("Marie Curie", ["Q♣", "9♦","A♥", "Q♠", "8♠", "A♣", "Q♦"])
        .ajouter_carte("Allan Turing", ["8♣", "8♥","A♥", "Q♠", "8♠", "A♣", "Q♦"])
        .ajouter_carte("Margaret Hamilton", ["J♦", "7♠","A♥", "Q♠", "8♠", "A♣", "Q♦"])
        .lancer_phase_abattage()
        .verifier_combinaison_joueur("Albert Einstein", Full(ValeurCarte.DAME, ValeurCarte.AS))
        .verifier_combinaison_joueur("Marie Curie", Full(ValeurCarte.AS, ValeurCarte.DAME))
        .verifier_combinaison_joueur("Allan Turing", Full(ValeurCarte.AS, ValeurCarte.HUIT))
        .verifier_combinaison_joueur("Margaret Hamilton", DoublePaire(ValeurCarte.AS, ValeurCarte.DAME, ValeurCarte.VALET))
        .valider_gagnant("Albert Einstein")
        .valider_combinaison_gagnante(Full(ValeurCarte.DAME, ValeurCarte.AS)))

def test_abattage_phase_avec_4_joueurs_second_round():
    (AbattageTest()
        .ajouter_joueur("Albert Einstein")
        .ajouter_joueur("Marie Curie")
        .ajouter_joueur("Allan Turing")
        .ajouter_joueur("Margaret Hamilton")
        .ajouter_carte("Albert Einstein", ["A♠", "4♥","10♥" ,"6♦", "4♠", "Q♦", "Q♣"])
        .ajouter_carte("Marie Curie", ["K♣", "3♠","10♥" ,"6♦", "4♠", "Q♦", "Q♣"])
        .ajouter_carte("Allan Turing", ["Q♥", "2♣","10♥" ,"6♦", "4♠", "Q♦", "Q♣"])
        .ajouter_carte("Margaret Hamilton", ["J♦", "A♦","10♥" ,"6♦", "4♠", "Q♦", "Q♣"])
        .lancer_phase_abattage()
        .valider_combinaison_gagnante(Brelan(ValeurCarte.DAME, ValeurCarte.DIX))
        .verifier_combinaison_joueur("Albert Einstein", DoublePaire(ValeurCarte.DAME, ValeurCarte.QUATRE, ValeurCarte.AS))
        .verifier_combinaison_joueur("Marie Curie", Paire(ValeurCarte.DAME,ValeurCarte.ROI))
        .verifier_combinaison_joueur("Allan Turing", Brelan(ValeurCarte.DAME, ValeurCarte.DIX))
        .verifier_combinaison_joueur("Margaret Hamilton", Paire(ValeurCarte.DAME,ValeurCarte.AS))
        .valider_gagnant("Allan Turing"))
        
class AbattageTest:
    def __init__(self):
        piocher_plusieurs_cartes = PiocherPlusieursCartes()
        self.table = Table(piocher_plusieurs_cartes) 
        manipuler_carte = ManipulerCartes()
        carte_haute_detecteur = CarteHauteDetecteur()
        paire_detecteur = PaireDetecteur(manipuler_carte)
        double_paire_detecteur = DoublePairDetecteur(manipuler_carte)
        brelan_detecteur = BrelanDetecteur(manipuler_carte)
        suite_detecteur = SuiteDetecteur(manipuler_carte)
        couleur_detecteur = CouleurDetecteur(manipuler_carte)
        full_detecteur = DetecteurFull(manipuler_carte)
        carre_detecteur =  CarreDetecteur(manipuler_carte)
        quinte_flush_detecteur = QuinteFlushDetecteur(manipuler_carte, suite_detecteur)
        meilleure_combinaison_detecteur = MeilleureCombinaisonDetecteur(carte_haute_detecteur, paire_detecteur, double_paire_detecteur, brelan_detecteur, suite_detecteur, couleur_detecteur, full_detecteur, carre_detecteur, quinte_flush_detecteur)        
        self.abattage_phase = AbattagePhase(self.table, meilleure_combinaison_detecteur)
        self.resultat_abattage = None

    def ajouter_joueur(self, nom_joueur):
        self.table.ajouter_joueur(nom_joueur)
        return self

    def ajouter_carte(self, nom_joueur, cartes_chiffre):
        for carte_chiffre in cartes_chiffre : 
            carte = Carte.parse(carte_chiffre)
            self.table.affecter_carte_au_joueur(nom_joueur, carte)
        return self

    def lancer_phase_abattage(self):
        self.resultat_abattage = self.abattage_phase.analyser_mains_poker_et_determiner_resultats_round()
        return self

    def verifier_combinaison_joueur(self, nom_joueur, combinaison):
        assert(self.resultat_abattage.combinaison_par_joueur[nom_joueur] == combinaison)
        return self

    def valider_gagnant(self, nom_joueur):
        assert(self.resultat_abattage.gagnants[0] == nom_joueur)
        return self

    def valider_combinaison_gagnante(self, combinaison_gagnante):
        assert(self.resultat_abattage.meilleure_combinaison[0] == combinaison_gagnante)
        return self