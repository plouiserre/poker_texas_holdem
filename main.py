from deck import assembler_deck_cartes

deck = assembler_deck_cartes()

for carte in deck : 
    print("Carte : Valeur carte "+str(carte.valeur)+", Couleur carte : "+str(carte.couleur))