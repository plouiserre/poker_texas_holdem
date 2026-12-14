from afficher_statistiques import afficher_gagnant_abattage, afficher_pourcentage_gagnant_duel_combinaison, afficher_pourcentage_meilleure_combinaison_abattage, afficher_stats_presences_combinaisons_abattage
from partie import Partie
from statistiques.poker_statistiques import PokerStatistiques
from statistiques.statistiques_combat_combinaison import StatistiquesCombatCombinaison
from statistiques.statistiques_combinaisons_gagnantes import StatistiquesCombinaisonsGagnantes
from statistiques.statistiques_joueurs_gagnants import StatistiquesJoueursGagnants
from statistiques.statistiques_presence_combinaison import StatistiquesPresenceCombinaisons
from tirage.piocher_plusieurs_cartes import PiocherPlusieursCartes

piocher_plusieurs_cartes = PiocherPlusieursCartes()
partie = Partie()

joueurs = []
nombre_round = 0

print("Qui sont les joueurs?")
while True : 
    raw = input("> ")
    if raw == "stop" :
        break
    else :         
        partie.ajouter_joueur(raw)

print("Combien de rounds seront réalisés?")
raw = input("> ")
nombre_round = int(raw)

partie.definit_nombre_round(nombre_round)

resultats_partie = partie.lancer_la_partie()
statistiques_presence_combinaison = StatistiquesPresenceCombinaisons(resultats_partie)
statistiques_joueurs_gagnants = StatistiquesJoueursGagnants(resultats_partie)
statistiques_combinaisons_gagnantes = StatistiquesCombinaisonsGagnantes(resultats_partie)
statistiques_combat_combinaison = StatistiquesCombatCombinaison(resultats_partie)
poker_statistiques = PokerStatistiques(statistiques_presence_combinaison, statistiques_joueurs_gagnants, statistiques_combinaisons_gagnantes, statistiques_combat_combinaison)

stats_resultats = poker_statistiques.calculer_toutes_statistiques()

afficher_stats_presences_combinaisons_abattage(stats_resultats)
afficher_gagnant_abattage(stats_resultats)
afficher_pourcentage_meilleure_combinaison_abattage(stats_resultats)
afficher_pourcentage_gagnant_duel_combinaison(stats_resultats)