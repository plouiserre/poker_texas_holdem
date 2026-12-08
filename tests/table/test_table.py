from carte import Carte
from table.table import Table
from tirage.piocher_plusieurs_cartes import PiocherPlusieursCartes
from tests.fake_piocher_carte import FakePiocherCarte

def test_table_actions_random():
    (TableTest(PiocherPlusieursCartes())
        .ajouter_joueur("Albert Einstein")
        .ajouter_joueur("Marie Curie")
        .ajouter_joueur("Alan Turing")
        .ajouter_joueur("Margaret Hamilton")
        .piocher_une_carte("Albert Einstein")
        .piocher_une_carte("Marie Curie")
        .piocher_une_carte("Alan Turing")
        .piocher_une_carte("Margaret Hamilton")
        .piocher_une_carte("Albert Einstein")
        .piocher_une_carte("Marie Curie")
        .piocher_une_carte("Alan Turing")
        .piocher_une_carte("Margaret Hamilton")
        .valider_joueurs_carte_main()
        .bruler_une_carte()
        .retourner_une_carte()
        .retourner_une_carte()
        .retourner_une_carte()
        .bruler_une_carte()
        .retourner_une_carte()
        .bruler_une_carte()
        .retourner_une_carte()
        .valider_cartes_brulees()
        .valider_cartes_board_affectes_joueurs())
    
def test_table_actions_deterministes():
    cartes_fake = ["K♣","Q♥","Q♦","J♠", "J♣","10♥","10♦","9♠","9♣","8♥","8♦","7♠","7♣","6♥","6♦","5♠"]
    (TableTest(FakePiocherCarte(cartes_fake))
        .ajouter_joueur("Albert Einstein")
        .ajouter_joueur("Marie Curie")
        .ajouter_joueur("Alan Turing")
        .ajouter_joueur("Margaret Hamilton")
        .piocher_une_carte("Albert Einstein")
        .piocher_une_carte("Marie Curie")
        .piocher_une_carte("Alan Turing")
        .piocher_une_carte("Margaret Hamilton")
        .piocher_une_carte("Albert Einstein")
        .piocher_une_carte("Marie Curie")
        .piocher_une_carte("Alan Turing")
        .piocher_une_carte("Margaret Hamilton")
        .valider_joueurs_carte_main()
        .bruler_une_carte()
        .retourner_une_carte()
        .retourner_une_carte()
        .retourner_une_carte()
        .bruler_une_carte()
        .retourner_une_carte()
        .bruler_une_carte()
        .retourner_une_carte()
        .valider_cartes_brulees()
        .valider_cartes_board_affectes_joueurs()
        .valider_carte_posséder_joueurs("Albert Einstein",["K♣","J♣","8♥","8♦","7♠","6♥","5♠"])
        .valider_carte_posséder_joueurs("Marie Curie",["Q♥","10♥","8♥","8♦","7♠","6♥","5♠"])
        .valider_carte_posséder_joueurs("Alan Turing",["Q♦","10♦","8♥","8♦","7♠","6♥","5♠"])
        .valider_carte_posséder_joueurs("Margaret Hamilton",["J♠","9♠","8♥","8♦","7♠","6♥","5♠"]))
    
class TableTest:
    def __init__(self, pioche_systeme):
        piocher_plusieurs_cartes = pioche_systeme
        self.table = Table(piocher_plusieurs_cartes)
    
    def ajouter_joueur(self, nom_joueur):
        self.table.ajouter_joueur(nom_joueur)
        return self
    
    def piocher_une_carte(self, nom_joueur):
        self.table.piocher_une_carte(nom_joueur)
        return self
    
    def bruler_une_carte(self):
        self.table.bruler_carte()
        return self
    
    def retourner_une_carte(self):
        self.table.retourner_carte()
        return self
    
    def valider_joueurs_carte_main(self):
        joueurs = self.table.avoir_joueurs()
        assert(len(joueurs["Albert Einstein"]) == 2)
        assert(len(joueurs["Marie Curie"]) == 2)
        assert(len(joueurs["Alan Turing"]) == 2)
        assert(len(joueurs["Margaret Hamilton"]) == 2)
        return self
    
    def valider_cartes_brulees(self): 
        cartes_brulees = self.table.avoir_cartes_brulees()
        assert(len(cartes_brulees) == 3)
        return self
        
    def valider_cartes_retournees(self): 
        cartes_retournees = self.table.avoir_cartes_retournees()
        assert(len(cartes_retournees) == 5)
        return self
        
    def valider_cartes_board_affectes_joueurs(self): 
        joueurs = self.table.avoir_joueurs()
        for nom_joueur in joueurs : 
            assert(len(joueurs[nom_joueur]) == 7)
        return self
    
    def valider_carte_posséder_joueurs(self, nom_joueur, carte_joueurs_attendues):
        joueurs = self.table.avoir_joueurs()
        cartes_joueurs = joueurs[nom_joueur]
        pareil = True
        for idx, _ in enumerate(cartes_joueurs) : 
            carte_joueur_affecte = cartes_joueurs[idx]
            carte_joueur_attendu = Carte.parse(carte_joueurs_attendues[idx])
            if carte_joueur_affecte.valeur != carte_joueur_attendu.valeur or carte_joueur_affecte.couleur != carte_joueur_attendu.couleur :
                pareil = False
                break
        assert(pareil == True)
        return self