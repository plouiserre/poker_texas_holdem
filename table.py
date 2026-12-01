class Table : 
    def __init__(self, multi_tirage):
        self.joueurs = {}
        self.multi_tirage = multi_tirage
        self.cartes_brulees = []
        self.cartes_retournees = []
    
    def ajouter_joueur(self, nom_joueur):
        self.joueurs[nom_joueur] = []
        
    def piocher_une_carte(self, nom_joueur):
        carte_piochee = self.multi_tirage.piocher_une_carte()
        self.joueurs[nom_joueur].append(carte_piochee)
        
    def bruler_carte(self):
        carte_brulee = self.multi_tirage.piocher_une_carte()
        self.cartes_brulees.append(carte_brulee)
        
    def retourner_carte(self):
        carte_retournee = self.multi_tirage.piocher_une_carte()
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