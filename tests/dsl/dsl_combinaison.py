from combinaison.carre import Carre
from combinaison.full import Full
from combinaison.carte_haute import CarteHaute
from combinaison.paire import Paire
from combinaison.quinte_flush import QuinteFlush
from combinaison.brelan import Brelan
from combinaison.double_paire import DoublePaire
from carte import CouleurCarte, ValeurCarte

def retrouver_combinaison(combinaison_initiale, autre_lettres): 
    if combinaison_initiale == "PA":
        return __retrouver_combinaison_paire(autre_lettres)
    elif combinaison_initiale == "CH":
        return __retrouver_carte_haute(autre_lettres)
    elif combinaison_initiale == "BR": 
        return __retrouver_brelan(autre_lettres)
    elif combinaison_initiale =="QF":
        return __retrouver_quinte_flush(autre_lettres)
    elif combinaison_initiale == "2P":
        return __retrouver_double_paire(autre_lettres)
    elif combinaison_initiale == "FU": 
        return __retrouver_full(autre_lettres)
    elif combinaison_initiale == "CA":
        return __retrouver_carre(autre_lettres)

def __retrouver_combinaison_paire(pair_lettres):
        carte_haute_paire = ValeurCarte.INDEFINI
        paire_combinaison = None
        if len(pair_lettres) == 1:
            pair_valeur = __retrouver_carte(pair_lettres)
            paire_combinaison = Paire(pair_valeur, carte_haute_paire)
        else : 
            pair_valeur = __retrouver_carte(pair_lettres[0:1])
            carte_haute_paire = __retrouver_carte(pair_lettres[1:2])
            paire_combinaison = Paire(pair_valeur, carte_haute_paire)
        return paire_combinaison

def __retrouver_carte_haute(carte_hautes_lettres): 
    plus_grosse_carte_haute = __retrouver_carte(carte_hautes_lettres)
    return CarteHaute(plus_grosse_carte_haute)

def __retrouver_brelan(brelans_lettres): 
    brelan_valeur = __retrouver_carte(brelans_lettres[0:1])
    plus_grosse_carte_haute = __retrouver_carte(brelans_lettres[1:2])
    return Brelan(brelan_valeur, plus_grosse_carte_haute)

def __retrouver_double_paire(two_pair_lettres): 
    valeur_premiere_paire = __retrouver_carte(two_pair_lettres[0:1])
    valeur_seconde_paire = __retrouver_carte(two_pair_lettres[1:2])
    plus_grosse_carte_haute = __retrouver_carte(two_pair_lettres[2:3])
    return DoublePaire(valeur_premiere_paire, valeur_seconde_paire, plus_grosse_carte_haute)

def __retrouver_quinte_flush(quinte_flush_letters): 
    quinte_flush_valeur = __retrouver_carte(quinte_flush_letters[0:1])
    quinte_flush_couleur = __get_color(quinte_flush_letters[1:2])
    return QuinteFlush(quinte_flush_valeur, quinte_flush_couleur)

def __retrouver_full(full_figure_letters): 
    deux_fois_cartes = __retrouver_carte(full_figure_letters[0:1])
    trois_fois_cartes = __retrouver_carte(full_figure_letters[1:2])
    return Full(deux_fois_cartes, trois_fois_cartes)

def __retrouver_carre(four_of_kind_letters):
    carre_carte = __retrouver_carte(four_of_kind_letters[0:1])
    carte_haute = __retrouver_carte(four_of_kind_letters[1:2])
    return Carre(carre_carte, carte_haute)

def __retrouver_carte(carte_lettres): 
    if carte_lettres == "A":
        return ValeurCarte.AS
    elif carte_lettres == "R":
        return ValeurCarte.ROI
    elif carte_lettres == "D":
        return ValeurCarte.DAME
    elif carte_lettres == "7":
        return ValeurCarte.SEPT
    elif carte_lettres == "6":
        return ValeurCarte.SIX
    elif carte_lettres == "5":
        return ValeurCarte.CINQ
    else : 
        return ValeurCarte.INDEFINI

def __get_color(color_letters): 
    if color_letters == "P":
        return CouleurCarte.PIQUES

def retrouver_nom_figure_a_partir_initial(combinaison_initiale): 
        name_figure = ""
        if combinaison_initiale == "PA": 
            name_figure = Paire.__name__
        elif combinaison_initiale == "CH":
            name_figure = CarteHaute.__name__
        elif combinaison_initiale == "BR":
            name_figure = Brelan.__name__
        elif combinaison_initiale == "QF":
            name_figure = QuinteFlush.__name__
        elif combinaison_initiale == "FU":
            name_figure = Full.__name__
        elif combinaison_initiale == "2P":
            name_figure = DoublePaire.__name__
        elif combinaison_initiale == "CA":
            name_figure = Carre.__name__
        return name_figure