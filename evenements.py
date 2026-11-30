"""
evenements.py - Tirage et gestion des événements aléatoires sans le module os.
"""
import random

def gerer_evenement_aleatoire(etat):
    """
    Sélectionne et applique un événement aléatoire.
    """
    tirage = random.randint(1, 6)
    print("\n--- ÉVÉNEMENT DU JOUR ---")
    if tirage == 1:
        print(" Événement : Pluie battante ! (+1 eau)")
        etat['eau'] += 1
    elif tirage == 2:
        print(" Événement : Un marchand de passage vous offre 5€ ! (+5€)")
        etat['money'] += 5
    elif tirage == 3:
        print(" Événement : Sécheresse ! Les cultures prennent 1 tour de retard.")
        for c in etat['cultures_actives']:
            c['tours_restants'] += 1
    elif tirage == 4:
        print(" Événement : Un bouquet surprise ! (+3 Fleurs en stock)")
        etat['stocks']['fleurs'] += 3
    elif tirage == 5:
        print(" Événement : Un voleur s'est introduit dans la ferme ! (-5€)")
        etat['money'] = max(0, etat['money'] - 5)
    else:
        print(" Journée calme : Aucun événement particulier.")
