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
from round.flop_phase import FlopPhase
from round.river_phase import RiverPhase
from round.turn_phase import TurnPhase
from round.pre_flop_phase import PreFlopPhase
from table.table import Table

class Round : 
    def __init__(self, joueurs, piochage):
        self.joueurs = joueurs
        self.piochage = piochage
        self.pre_flop_phase = None
        self.flop_phase = None
        self.turn_phase = None
        self.river_phase = None
        self.abattage_phase = None
        self.pre_flop_donnes = None
        self.flop_donnees = None
        self.turn_donnees = None
        self.river_donnees = None

    def lancer_round(self):
        self.__initialiser_le_round()
        self.pre_flop_donnes = self.pre_flop_phase.enclencher_preflop_et_recuperer_donnees()
        self.flop_donnees = self.flop_phase.enclencher_flop_et_recuperer_donnees()
        self.turn_donnees = self.turn_phase.enclencher_turn_et_recuperer_donnees()
        self.river_donnees = self.river_phase.enclencher_river_et_recuperer_donnees()
        resultats_round = self.abattage_phase.analyser_mains_poker_et_determiner_resultats_round()
        return resultats_round

    def __initialiser_le_round(self):
        table = Table(self.piochage) 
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
        self.pre_flop_phase = PreFlopPhase(self.joueurs, table)
        self.flop_phase = FlopPhase(table)
        self.turn_phase = TurnPhase(table)
        self.river_phase = RiverPhase(table)
        self.abattage_phase = AbattagePhase(table, meilleure_combinaison_detecteur)