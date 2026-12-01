
import random 

from donnees import charger_batiments, charger_evenements
from carte import initialiser_carte, afficher_carte
from ferme import (TYPES_DE_CULTURES, PRODUITS_ANIMAUX, action_planter, action_jardiner_arroser,action_grange, action_construire_puits, action_agrandir_ferme,faire_pousser_et_recolter, produire_animaux)
from evenement import gerer_evenement_aleatoire
from ressources import afficher_etat, ventes, calculer_score,valeur_stocks

# les constantes 
MONEY_INITIAL= 65
EAU_INITIAL = 3 
MAX_TOURS = 50 
OBJECTIF_MONEY = 500
GRID_SIZE  5
ACTIONS_PAR_TOUR = 1 # possibilité par tour 


def gere_fin_de_tour(etat):
print("\n>>> FIN DU TOUR <<<")
ventes(etat)
if etat['money'] >= OBJECTIF_MONEY:
  return true
faire_pousser_et_recolter(etat)
produire_animaux(etat)
gerer_evenement_aleatoire(etat)
etat['tour'] += ACTIONS_PAR_TOUR
return False 

def est_en_faillite(etat): # quand pas de plantation , pas assez d'argent pour planter , pas de stock à vendre 
  cout_min = min(c['cout'] for c in TYPES_DE_CULTURES.values())
  return(etat['money'] < cout_min and not etat['cumtures_actives']
         and valaeur_stocks(etat) == 0 etat['animaux'])

def afficher_menu(etat):
  cfg_g = etat['batiment']['grange']
  grange = (" Réparer la grange " if not etat['grange_finie'] else "Monter la grange de niveau " )
  puits = ( "Puiser de l'eau au puits " if etat ['puit'] else f"Construire le puits ( {etat[b'batiment']['puits']['cout_construcyion']}€," f"dès le tour {etat['batiment']['puits']['tour_debloquage']}")
  cfg_f = etat['batiment']['ferme']
    print("Menu (1-4 = 1 action) :")
    print("1. Planter une culture ( 3 cases )")
    print("2. Arroser (-1 eau, pousse -1 tour)")
    print( f"{grange} ( { cfg_f['cout_etape']}€/étape, {cfg_f['cout_niveau']}€/niveau)")
    print(f"4. {puits}")
    print("5. Agrandir la ferme ({cfg_f['cout_extension']}€, dès le tour {cfg_f['tour_premeire_extension']}")
    print("6. Voir la carte (gratuit)")
    print("7. Passer son tour")
    print("8. Quitter la partie")


def choisir_seed():
    saisie = input("\nSeed ( laisser vide pour aleatoire ) : ").strip()
    if saisie == "":
        val = rrandom.randint(1000,9999)
        random.seed(val)
        return f"{val} (auto)"
    if saisie.isdigit():
        random.seed(int(saisie))
    else:
        random.seed(saisie)
    return saisie


def main():
  print("*"*60)
  print("     BIENVENNUE A LA FERME TA GUEULE   " )
  print( "*" * 60 )
  etat = {
    "money" : MONEY_INITIAL,
    "eau" : EAU_INITIAL, 
    "tour" : 1,
    "actions":ACTIONS_PAR_TOUR,
    "seed_str":hoisir_seed():,
    "reparation": 0,
    "grange_finie": False ,
    "nieveau_grange": 0,
    "dernier_niveau":0,
    "animaux": False ,
    "puit": False ,
    "derniere_extension": None,
    "carte": initialiser_carte(GRID_SIZE),
    "stocks":stocks,
    "cultures_actives":[],
    "batiments":charger_batiment(),
    "evenements":charger_evenements(),
    
    }

    print(f"\nObjectif : atteindre {OBJECTIF_MONEY} € en {MAX_TOURS} tours maximum !")
    print("Chaque tour : un choix, puis les acheteurs, puis la pousse avance")

    victoire = False
    quitter = False

   while True:
        afficher_etat(etat, MAX_TOURS, OBJECTIF_MONEY, ACTIONS_PAR_TOUR)
        afficher_menu(etat)
        choix = input("\nVotre choix (1-8) : ").strip()

        if choix in ("1", "2", "3", "4", "5"):
            fait = False
            if choix == "1":
                fait = action_planter(etat)
            elif choix == "2":
                fait = action_jardiner_arroser(etat)
            elif choix == "3":
                fait = action_grange(etat)
            elif choix == "4":
                fait = action_construire_puits(etat)
            else:
                fait = action_agrandir_ferme(etat)
            if fait:
                etat['actions'] -= 1
                if etat['actions'] <= 0:
                    gerer_fin_de_tour(etat)
        elif choix == "6":
            afficher_carte(etat['carte'])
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
            print("\n ÉCHEC ! Aucune plantation et plus assez d'argent pour planter.")
            break

    if not quitter:
        calculer_score(etat, victoire, MAX_TOURS)


if __name__ == "__main__":
    main()
