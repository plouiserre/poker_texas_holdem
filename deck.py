from carte import Carte, CouleurCarte, ValeurCarte

def assembler_deck_cartes():
    toutes_les_cartes = []
    for valeur_carte in ValeurCarte:
        if valeur_carte == ValeurCarte.INDEFINI : 
            continue 
        for couleur_carte in CouleurCarte : 
            if couleur_carte == CouleurCarte.INDEFINI :
                continue
            carte = Carte(valeur_carte, couleur_carte)
            toutes_les_cartes.append(carte)
    return toutes_les_cartes