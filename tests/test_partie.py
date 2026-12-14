from partie import Partie

def test_lancer_la_partie_avec_100_round():
    (PartieTest()
     .ajouter_joueur("Albert Einstein")
     .ajouter_joueur("Marie Curie")
     .ajouter_joueur("Allan Turing")
     .ajouter_joueur("Margaret Hamilton")
     .lancer_partie()
     .confirmer_que_tous_les_rounds_ont_ete_lances()
     .confirmer_que_tous_les_rounds_ont_ete_analyzses())

class PartieTest : 
    def __init__(self):
        self.partie = Partie()
        self.nbr_round = 0
        self.partie_resultats = None

    def ajouter_joueur(self, nom_joueur):
        self.partie.ajouter_joueur(nom_joueur)
        return self

    def definit_nombre_round(self, nombre_round): 
        self.partie.definit_nombre_round(nombre_round)
        return self

    def lancer_partie(self): 
        self.partie_resultats = self.partie.lancer_la_partie()
        return self

    def confirmer_que_tous_les_rounds_ont_ete_lances(self): 
        assert(len(self.partie_resultats) == self.nbr_round)
        return self

    def confirmer_que_tous_les_rounds_ont_ete_analyzses(self): 
        for round_resultat in self.partie_resultats : 
            assert((len(round_resultat.gagnants)> 0) == True)
            assert((len(round_resultat.combinaison_par_joueur)> 0) == True)
            assert((round_resultat.meilleure_combinaison != "None") == True)
        return self