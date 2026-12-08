class Table : 
    def __init__(self, piocher_plusieurs_cartes):
        self.joueurs = {}
        self.piocher_plusieurs_cartes = piocher_plusieurs_cartes
        self.cartes_brulees = []
        self.cartes_retournees = []
    
    def ajouter_joueur(self, nom_joueur):
        self.joueurs[nom_joueur] = []
        
    def piocher_une_carte(self, nom_joueur):
        carte_piochee = self.piocher_plusieurs_cartes.piocher_une_carte()
        self.joueurs[nom_joueur].append(carte_piochee)
        
    def bruler_carte(self):
        carte_brulee = self.piocher_plusieurs_cartes.piocher_une_carte()
        self.cartes_brulees.append(carte_brulee)
        return carte_brulee

    def retourner_cartes_flop(self):
        premiere_carte = self.piocher_plusieurs_cartes.piocher_une_carte()
        deuxieme_carte = self.piocher_plusieurs_cartes.piocher_une_carte()
        troisieme_carte = self.piocher_plusieurs_cartes.piocher_une_carte()
        cartes_au_flop = [premiere_carte, deuxieme_carte, troisieme_carte]
        return cartes_au_flop

    def retourner_carte_turn(self): 
        carte_turn = self.piocher_plusieurs_cartes.piocher_une_carte()
        return carte_turn

    def retourner_carte_river(self): 
        carte_river = self.piocher_plusieurs_cartes.piocher_une_carte()
        return carte_river
        
    def retourner_carte(self):
        carte_retournee = self.piocher_plusieurs_cartes.piocher_une_carte()
        self.cartes_retournees.append(carte_retournee)
        for nom_joueur in self.joueurs : 
            self.joueurs[nom_joueur].append(carte_retournee)
            
    def avoir_joueurs(self):
        return self.joueurs
    
    def avoir_joueur(self, nom_joueur):
        return self.joueurs[nom_joueur]
    
    def avoir_cartes_brulees(self):
        return self.cartes_brulees
    
    def avoir_cartes_retournees(self):
        return self.cartes_retournees

    def affecter_carte_a_tous_les_joueurs(self, cartes):
        for nom_joueur in self.joueurs : 
            for carte in cartes :
                self.joueurs[nom_joueur].append(carte)

    def affecter_carte_au_joueur(self, nom_joueur, carte):
        self.joueurs[nom_joueur].append(carte)