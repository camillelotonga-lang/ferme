import random

def gerer_evenement_aleatoire(etat):
    #attribue et applique un event aléatoire
    tirage = random.randint(1, 6)
    print("\n... ! ÉVÉNEMENT ! ...")
    if tirage == 1:
        print(" Événement : Pluie battante ! (+1 eau)")
        etat['eau'] += 1
    elif tirage == 2:
        print(" Événement : Marchand généreux t'offre 5€ ! (+5€)")
        etat['money'] += 5
    elif tirage == 3:
        print(" Événement : Sécheresse ! Les cultures prennent 1 tour de retard.")
        for c in etat['cultures_actives']:
            c['tours_restants'] += 1
    elif tirage == 4:
        print(" Événement : Un bouquet surprise ! (+3 Flw)")
        etat['stocks']['fleurs'] += 3
    elif tirage == 5:
        print(" Événement : Un voleur s'est introduit dans la ferme ! (-5€)")
        etat['money'] = max(0, etat['money'] - 5)
    else:
        print(" Journée calme : Aucun événement particulier.")
