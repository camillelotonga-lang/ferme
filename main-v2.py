
import random

from donnees import charger_batiments, charger_evenements
from carte import initialiser_carte, afficher_carte
from ferme import (TYPES_CULTURES, action_planter, action_jardiner_arroser,
                   action_reparer_grange, action_construire_puits,
                   faire_pousser_et_recolter, produire_batiments)
from evenements import gerer_evenement_aleatoire
from ressources import (afficher_etat, action_vendre_recoltes,
                        calculer_score, valeur_stocks)

# ==========================================
# CONSTANTES
# ==========================================
MONEY_INITIAL = 65
EAU_INITIALE = 3
MAX_TOURS = 50
OBJECTIF_MONEY = 500
GRID_SIZE = 5
ACTIONS_PAR_TOUR = 3


def gerer_fin_de_tour(etat):
    """Pousse, récolte, bâtiments, événement, puis passage au tour suivant."""
    print("\n>>> FIN DU TOUR : RÉSOLUTION <<<")
    faire_pousser_et_recolter(etat)
    produire_batiments(etat)
    gerer_evenement_aleatoire(etat)
    etat['tour'] += 1
    etat['actions'] = ACTIONS_PAR_TOUR


def est_en_faillite(etat):
    """Plus d'argent pour planter, aucune culture en cours et aucun stock à vendre."""
    cout_min = min(c['cout'] for c in TYPES_CULTURES.values())
    return (etat['money'] < cout_min and not etat['cultures_actives']
            and valeur_stocks(etat) == 0)


def afficher_menu(etat):
    puits = ("Puiser de l'eau au puits" if etat['puit']
             else f"Construire le puits ({etat['batiments']['puits']['cout_construction']}€, "
                  f"dès le tour {etat['batiments']['puits']['tour_deblocage']})")
    print("Menu (1-4 = 1 action) :")
    print("1. Planter une culture")
    print("2. Arroser (-1 eau, pousse -1 tour)")
    print("3. Réparer la grange")
    print(f"4. {puits}")
    print("5. Voir la carte (gratuit)")
    print("6. Vendre les stocks (gratuit)")
    print("7. Terminer le tour")
    print("8. Quitter la partie")


def choisir_seed():
    saisie = input("\nSeed (laisser vide pour aléatoire) : ").strip()
    if saisie == "":
        val = random.randint(1000, 9999)
        random.seed(val)
        return f"{val} (auto)"
    if saisie.isdigit():
        random.seed(int(saisie))
    else:
        random.seed(saisie)
    return saisie


def main():
    print("     BIENVENUE À LA FERME - SIMULATION EN PYTHON     ")
    etat = {
        "money": MONEY_INITIAL,
        "eau": EAU_INITIALE,
        "tour": 1,
        "grange_niveau":0,
        "grange_tour_nv":0,
        "seed_str": choisir_seed(),
        "reparations": 0,
        "grange_finie": False,
        "animaux":False,
        "carte": initialiser_carte(taille),
        "stocks": {c['stock']: 0 for c in TYPES_CULTURES.values()},
        "cultures_actives": [],
        "stock_flw":0,
        "stock_pdt":0,
        "stock_pom":0,
        "stock_carr":0,
        "batiments": charger_batiments(),
        "evenements": charger_evenements(),
    }

    print(f"\nObjectif : atteindre {OBJECTIF_MONEY} € avant la fin du tour {MAX_TOURS} !")
    print(f"Vous avez {ACTIONS_PAR_TOUR} actions par tour.")

    victoire = False
    quitter = False
    while True:
        afficher_etat(etat, MAX_TOURS, OBJECTIF_MONEY, ACTIONS_PAR_TOUR)
        afficher_menu(etat)
        choix = input("\nVotre choix (1-8) : ").strip()

        if choix in ("1", "2", "3", "4"):
            if etat['actions'] <= 0:
                print("\n Plus d'actions ce tour-ci ! Vendez ou terminez le tour (7).")
            else:
                fait = False
                if choix == "1":
                    fait = action_planter(etat, GRID_SIZE)
                elif choix == "2":
                    fait = action_jardiner_arroser(etat)
                elif choix == "3":
                    fait = action_reparer_grange(etat)
                else:
                    fait = action_construire_puits(etat)
                if fait:
                    etat['actions'] -= 1
        elif choix == "5":
            afficher_carte(etat['carte'])
        elif choix == "6":
            action_vendre_recoltes(etat)
        elif choix == "7":
            gerer_fin_de_tour(etat)
        elif choix == "8":
            print("\nPartie abandonnée. À bientôt !")
            quitter = True
            break
        else:
            print("\n Choix invalide : entrez un nombre entre 1 et 8.")

        # Victoire / défaite
        if etat['money'] >= OBJECTIF_MONEY:
            victoire = True
            print(f"\n FÉLICITATIONS ! Vous avez atteint {OBJECTIF_MONEY} € !")
            break
        if etat['tour'] > MAX_TOURS:
            print("\n TEMPS ÉCOULÉ ! Le nombre maximum de tours est dépassé.")
            break
        if est_en_faillite(etat):
            print("\n FAILLITE ! Plus d'argent, de cultures ni de stock : la ferme est perdue.")
            break

    if not quitter:
        calculer_score(etat, victoire, MAX_TOURS)


if __name__ == "__main__":
    main()
