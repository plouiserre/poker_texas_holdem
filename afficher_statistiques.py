from combinaison.brelan import Brelan
from combinaison.carre import Carre
from combinaison.carte_haute import CarteHaute
from combinaison.couleur import Couleur
from combinaison.double_paire import DoublePaire
from combinaison.full import Full
from combinaison.paire import Paire
from combinaison.quinte_flush import QuinteFlush
from combinaison.suite import Suite

def afficher_stats_presences_combinaisons_abattage(stats_resultats):
    print("----------------% combinaisons présentes----------------")
    stats = stats_resultats.pourcentage_presence_combinaison_abattage
    print("ce sont toutes les combinaisons présentes")
    __afficher_les_stats_combinaisons_presentes(stats)

def __afficher_les_stats_combinaisons_presentes(stats):
    __retourner_combinaisons_pourcentages_et_afficher(stats, CarteHaute.__name__)
    __retourner_combinaisons_pourcentages_et_afficher(stats, Paire.__name__)
    __retourner_combinaisons_pourcentages_et_afficher(stats, DoublePaire.__name__)
    __retourner_combinaisons_pourcentages_et_afficher(stats, Brelan.__name__)
    __retourner_combinaisons_pourcentages_et_afficher(stats, Suite.__name__)
    __retourner_combinaisons_pourcentages_et_afficher(stats, Couleur.__name__)
    __retourner_combinaisons_pourcentages_et_afficher(stats, Full.__name__)
    __retourner_combinaisons_pourcentages_et_afficher(stats, Carre.__name__)
    __retourner_combinaisons_pourcentages_et_afficher(stats, QuinteFlush.__name__)
    
def __retourner_combinaisons_pourcentages_et_afficher(stats, nom_combinaison):
    combinaison_pourcentage = __retourner_pourcentage_combinaisons_presente(stats, nom_combinaison)
    combinaison_pourcentage_round = round(combinaison_pourcentage, 2)
    print(nom_combinaison+" is "+str(combinaison_pourcentage_round)+"%")    
    
def __retourner_pourcentage_combinaisons_presente(stats, combinaison): 
    if combinaison in stats : 
        pourcentage = stats[combinaison]*100
        return pourcentage
    return 0

def afficher_gagnant_abattage(stats_resultats):
    print("----------------% gagnants pour chaque joueurs----------------")
    __afficher_joueur_gagnant_pourcentage(stats_resultats.pourcentage_joueurs_gagnant_abattage)

def __afficher_joueur_gagnant_pourcentage(stats_gagnants):
    for joueur in stats_gagnants : 
        pourcentage = str(round(stats_gagnants[joueur]*100, 2))
        print(joueur+" gagne "+pourcentage+"%")

def afficher_pourcentage_meilleure_combinaison_abattage(stats_resultats):
    print("----------------% gagnant chaque combinaison----------------")
    __afficher_pourcentage_combinaison_victoire(stats_resultats.pourcentage_combinaison_gagnante_abattage)

def __afficher_pourcentage_combinaison_victoire(stats_toutes_combinaisons): 
    for combinaison in stats_toutes_combinaisons : 
        pourcentage = str(round(stats_toutes_combinaisons[combinaison]*100, 2))
        print(combinaison+" gagne "+pourcentage+"%")

def afficher_pourcentage_gagnant_duel_combinaison(stats_resultats):
    print("----------------% victoire duel pour chaque combinaison----------------")
    stats_toutes_combinaisons = stats_resultats.pourcentage_combat_combinaison_abattage
    for combinaison in stats_toutes_combinaisons : 
            pourcentage = str(round(stats_toutes_combinaisons[combinaison]*100, 2))
            print(combinaison+" gagne "+pourcentage+"% de ces combats")