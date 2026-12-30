from table.comparaison_resultat import ComparaisonResultat
from round.phase_resultat.round_resultat import RoundResultat
from tests.dsl.dsl_combinaison import retrouver_combinaison
from tests.dsl.dsl_joueur import retrouver_joueur

def convertir_round_resultats_chiffres(round_resultats_chiffres): 
        tous_les_resultats_chiffres = round_resultats_chiffres.split("_")
        meilleure_combinaison = __retrouver_meilleure_combinaison(tous_les_resultats_chiffres[0])
        combinaisons = __retrouver_toutes_combinaisons(tous_les_resultats_chiffres[1])
        gagnants = __retrouver_gagnants(tous_les_resultats_chiffres[2])
        resultat_comparaison = ComparaisonResultat.Creer(gagnants, meilleure_combinaison)
        round_resultat = RoundResultat.create_round_resultat(resultat_comparaison, combinaisons)
        return round_resultat

def __retrouver_meilleure_combinaison(meilleure_combinaison_str):
    deux_premieres_lettres = meilleure_combinaison_str[0:2]
    combinaisons = []
    combinaison = retrouver_combinaison(deux_premieres_lettres, meilleure_combinaison_str[2:len(meilleure_combinaison_str)])
    combinaisons.append(combinaison)
    return combinaisons

def __retrouver_toutes_combinaisons(combinaisons_chiffres):
    toutes_combinaisons_chiffres = combinaisons_chiffres.split("-")
    combinaisons = {}
    for combinaison_chiffre in toutes_combinaisons_chiffres : 
        combinaison_part = combinaison_chiffre.split(":")
        player_name = retrouver_joueur(combinaison_part[0])
        figure = retrouver_combinaison(combinaison_part[1][0:2], combinaison_part[1][2:len(combinaison_part[1])])
        combinaisons[player_name] = figure
    return combinaisons

def __retrouver_gagnants(gagnants_lettre): 
    players_name = []
    initiales = gagnants_lettre.split(":")[1]    
    joueurs_premiere_lettre = initiales.split("-")
    for joueur_premiere_lettre in joueurs_premiere_lettre : 
        player_name = retrouver_joueur(joueur_premiere_lettre)
        players_name.append(player_name)
    return players_name