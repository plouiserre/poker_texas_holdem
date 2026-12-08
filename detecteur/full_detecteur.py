from carte import Carte, ValeurCarte
from combinaison.full import Full

from typing import Iterator

class DetecteurFull : 
    def __init__(self, manipuler_les_cartes):
        self.manipuler_les_cartes = manipuler_les_cartes
        self.__init_comptage()

    def detecte_full(self, combinaison : Iterator[Carte]):
        self.__init_comptage()
        cartes_classes_par_valeur = self.manipuler_les_cartes.compter_cartes(combinaison)
        for carte in cartes_classes_par_valeur :
            nombre_cartes = cartes_classes_par_valeur[carte]
            if nombre_cartes == 3 : 
                self.toutes_les_cartes_presentes_trois_fois.append(carte)
            elif nombre_cartes == 2 : 
                self.toutes_les_cartes_presentes_deux_fois.append(carte)
        if len(self.toutes_les_cartes_presentes_trois_fois) == 1 and len(self.toutes_les_cartes_presentes_deux_fois) == 1 : 
            return Full(self.toutes_les_cartes_presentes_deux_fois[0], self.toutes_les_cartes_presentes_trois_fois[0])
        elif len(self.toutes_les_cartes_presentes_trois_fois ) == 2 : 
            premier_choix = self.toutes_les_cartes_presentes_trois_fois[0]
            second_choix = self.toutes_les_cartes_presentes_trois_fois[1]
            if premier_choix < second_choix : 
                return Full(premier_choix, second_choix)
            else : 
                return Full(second_choix, premier_choix)
        elif len(self.toutes_les_cartes_presentes_trois_fois) == 1 and len(self.toutes_les_cartes_presentes_deux_fois) == 2 : 
            premier_choix_deux_exemplaires = self.toutes_les_cartes_presentes_deux_fois[0]
            deuxieme_choix_deux_exemplaires = self.toutes_les_cartes_presentes_deux_fois[1]
            if premier_choix_deux_exemplaires < deuxieme_choix_deux_exemplaires : 
                return Full(deuxieme_choix_deux_exemplaires, self.toutes_les_cartes_presentes_trois_fois[0])
            else : 
                return Full(premier_choix_deux_exemplaires, self.toutes_les_cartes_presentes_trois_fois[0])
        else : 
            return None

    def __init_comptage(self):
        self.carte_presentes_deux_fois = ValeurCarte.INDEFINI
        self.carte_presentes_trois_fois = ValeurCarte.INDEFINI
        self.toutes_les_cartes_presentes_trois_fois = []
        self.toutes_les_cartes_presentes_deux_fois = []