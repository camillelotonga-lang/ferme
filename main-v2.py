"""
main.py - Boucle principale du jeu de simulation de ferme.
Projet de programmation Python (CLI au tour par tour).

Ce module contient l'initialisation du jeu, la gestion du seed, la boucle principale,
le menu interactif, la mise à jour des tours, la vérification des conditions de victoire/défaite
et le calcul du score final, sans aucune Programmation Orientée Objet (pas de classes)
et sans module externe/os.
"""

import random
import json

# ==========================================
# CONSTANTES ET CONFIGURATION DU JEU
# ==========================================
money = 65
eau = 3
fin = 50
Objectif = 1000
grille = 5

TYPES_CULTURES = {
    "a": {"nom": "Fleurs", "symbole": "F", "cout": 10, "pousse": 2, "eau_requise": 1, "rendement": 6, "valeur": 6},
    "b": {"nom": "Pommes de terre", "symbole": "P", "cout": 15, "pousse": 4, "eau_requise": 1, "rendement": 6, "valeur": 8},
    "c": {"nom": "Carottes", "symbole": "C", "cout": 15, "pousse": 3, "eau_requise": 2, "rendement": 6, "valeur": 11},
    "d": {"nom": "Pommes", "symbole": "A", "cout": 20, "pousse": 6, "eau_requise": 2, "rendement": 6, "valeur": 15}
}

# ==========================================
# CHARGEMENT DES DONNÉES EXTERNES (JSON)
# ==========================================
def charger_fichiers_json():
    """
    Charge les configurations externes depuis les fichiers JSON si disponibles,
    sinon retourne des structures par défaut (sans utiliser le module os).
    """
    batiments = {}
    evenements = []
    
    try:
        with open("data/batiments.json", "r", encoding="utf-8") as f:
            batiments = json.load(f)
    except FileNotFoundError:
        pass
    except Exception as e:
        print(f"[Avertissement] Erreur lecture batiments.json: {e}")
            
    try:
        with open("data/evenements.json", "r", encoding="utf-8") as f:
            evenements = json.load(f)
    except FileNotFoundError:
        pass
    except Exception as e:
        print(f"[Avertissement] Erreur lecture evenements.json: {e}")
            
    return batiments, evenements

# ==========================================
# INITIALISATION ET GESTION DE LA CARTE
# ==========================================
def initialiser_carte(taille=GRID_SIZE):
    """
    Crée une grille 2D de taille x taille initialisée avec des espaces 'G' (Grange/Herbe/Sol).
    Returns:
        list[list[str]]: Grille 2D représentant la ferme.
    """
    carte = [["." for _ in range(taille)] for _ in range(taille)]
    # Zone initiale nettoyée/préparée
    for r in range(2):
        for c in range(3):
            carte[r][c] = "G"
    return carte

def afficher_carte(carte):
    """
    Affiche la carte 2D dans la console avec les numéros de lignes et de colonnes.
    """
    print("\n--- CARTE DE LA FERME ---")
    header = "    " + " ".join([str(c) for c in range(len(carte[0]))])
    print(header)
    print("   " + "-" * (len(carte[0]) * 2 + 1))
    for r_idx, ligne in enumerate(carte):
        print(f"{r_idx} | " + " ".join(ligne) + " |")
    print("   " + "-" * (len(carte[0]) * 2 + 1))
    print("Légende : G = Sol cultivable, . = Terre brute, F = Fleurs, P = Pdt, C = Carottes, A = Pommes, W = Puits\n")

# ==========================================
# AFFICHAGE DE L'ÉTAT DU JEU
# ==========================================
def afficher_etat(etat):
    """
    Affiche un résumé clair des ressources, du tour courant et des stocks.
    """
    rep_count = etat['reparations']
    statut_grange = "Complète (+2 eau/2t)" if etat['grange_finie'] else f"En réparation ({rep_count}/3)"
    statut_puits = "Construit" if etat['puit'] else "Non construit"

    print("=" * 60)
    print(f" TOUR {etat['tour']} / {MAX_TOURS} | Seed : {etat['seed_str']}")
    print(f" Argent : {etat['money']} € / {OBJECTIF_MONEY} € | Eau : {etat['eau']} unités")
    print(f" Grange : {statut_grange} | Puits : {statut_puits}")
    stocks_str = ", ".join([f"{k.capitalize()}: {v}" for k, v in etat['stocks'].items()])
    print(f" Stocks récoltés : {stocks_str}")
    print("=" * 60)

# ==========================================
# ACTIONS DU JOUEUR
# ==========================================
def action_planter(etat):
    """
    Permet au joueur de choisir et de planter une culture sur une case libre.
    """
    print("\n--- CHOIX DE LA CULTURE ---")
    for key, item in TYPES_CULTURES.items():
        print(f"{key}) {item['nom']} : Coût: {item['cout']}€ | Temps de pousse: {item['pousse']} tours | Eau: {item['eau_requise']} | Prix vente: {item['valeur']}€/unité")
    
    choix = input("Votre choix (a/b/c/d ou entrée pour annuler) : ").strip().lower()
    if choix not in TYPES_CULTURES:
        print("Action annulée ou option invalide.")
        return

    culture = TYPES_CULTURES[choix]
    if etat['money'] < culture['cout']:
        print(f" Solde insuffisant ! Il vous faut {culture['cout']}€ (vous avez {etat['money']}€).")
        return

    # Saisie des coordonnées
    try:
        ligne_input = input(f"Ligne (0 à {GRID_SIZE-1}) : ").strip()
        col_input = input(f"Colonne (0 à {GRID_SIZE-1}) : ").strip()
        r = int(ligne_input)
        c = int(col_input)
        if not (0 <= r < GRID_SIZE and 0 <= c < GRID_SIZE):
            print(" Coordonnées hors limites de la carte !")
            return
    except ValueError:
        print(" Erreur : Veuillez entrer des nombres entiers valides pour la position.")
        return

    if etat['carte'][r][c] not in [".", "G"]:
        print(" Cette case est déjà occupée !")
        return

    # Inscription de la plantation
    etat['money'] -= culture['cout']
    etat['carte'][r][c] = culture['symbole']
    etat['cultures_actives'].append({
        "type": culture['nom'],
        "symbole": culture['symbole'],
        "pos": (r, c),
        "tours_restants": culture['pousse'],
        "rendement": culture['rendement'],
        "valeur": culture['valeur']
    })
    print(f" Succès ! {culture['nom']} plantée(s) en position ({r}, {c}). (-{culture['cout']}€)")

def action_jardiner_arroser(etat):
    """
    Arrose les plantations actives pour accélérer la pousse de 1 tour.
    """
    if len(etat['cultures_actives']) == 0:
        print(" Aucune culture en cours de pousse à arroser.")
        return
    if etat['eau'] <= 0:
        print(" Plus d'eau disponible ! Pensez à construire le puits ou réparer la grange.")
        return

    etat['eau'] -= 1
    for c in etat['cultures_actives']:
        if c['tours_restants'] > 0:
            c['tours_restants'] -= 1
    print(" Arrosage effectué ! Le temps de pousse de toutes vos cultures a été réduit de 1 tour.")

def action_reparer_grange(etat):
    """
    Progression de la réparation de la grange (3 étapes à 5€).
    """
    if etat['grange_finie']:
        print(" La grange est déjà entièrement réparée !")
        return
    if etat['money'] < 5:
        print(" Solde insuffisant ! La réparation coûte 5€.")
        return

    etat['money'] -= 5
    etat['reparations'] += 1
    print(f" Travaux avancés : Grange réparée à {etat['reparations']}/3. (-5€)")
    if etat['reparations'] >= 3:
        etat['grange_finie'] = True
        print(" FÉLICITATIONS ! Grange complètement réparée ! Elle produira +2 eau tous les 2 tours.")

def action_construire_puits(etat):
    """
    Construit le puits (débloqué au tour 8 pour 20€) ou récolte de l'eau s'il est déjà bâti.
    """
    if not etat['puit']:
        if etat['tour'] < 8:
            print(f" Le puits sera débloqué à partir du tour 8 (Tour actuel : {etat['tour']}).")
            return
        if etat['money'] < 20:
            print(f" Solde insuffisant ! La construction du puits coûte 20€ (vous avez {etat['money']}€).")
            return
        
        etat['money'] -= 20
        etat['puit'] = True
        # Emplacement du puits sur la carte
        etat['carte'][4][4] = "W"
        print(" Le Puits a été construit avec succès en (4, 4) ! (-20€)")
        print(" Vous pouvez maintenant puiser de l'eau chaque jour.")
    else:
        etat['eau'] += 1
        print(" Vous avez puisé de l'eau dans le puits (+1 eau).")

def action_vendre_recoltes(etat):
    """
    Permet de vendre les stocks accumulés au marché local pour gagner de l'argent.
    """
    total_valeur = 0
    print("\n--- MARCHÉ & CLIENTS ---")
    if sum(etat['stocks'].values()) == 0:
        print(" Vos stocks sont vides. Récoltez des produits avant de pouvoir vendre !")
        return

    for prod, qte in etat['stocks'].items():
        if qte > 0:
            val = qte * (6 if prod == "fleurs" else 8 if prod == "pdt" else 11 if prod == "carottes" else 15)
            print(f"- {qte} x {prod} = {val}€")
            total_valeur += val
            etat['stocks'][prod] = 0

    etat['money'] += total_valeur
    print(f" Vente effectuée avec succès ! Vous gagnez +{total_valeur}€.")

# ==========================================
# RÉSOLUTIONS ET ÉVÉNEMENTS DE FIN DE TOUR
# ==========================================
def gerer_fin_de_tour(etat):
    """
    Met à jour la poussée des cultures, récolte les produits mûrs,
    déclenche les bonus de bâtiments et tire un événement aléatoire.
    """
    print("\n>>> FIN DU TOUR : RÉSOLUTION DES ACTIONS <<<")
    
    # 1. Pousse des cultures et récolte
    cultures_restantes = []
    for c in etat['cultures_actives']:
        c['tours_restants'] -= 1
        if c['tours_restants'] <= 0:
            # Récolte
            symb = c['symbole']
            qte = c['rendement']
            if symb == "F":
                etat['stocks']['fleurs'] += qte
            elif symb == "P":
                etat['stocks']['pdt'] += qte
            elif symb == "C":
                etat['stocks']['carottes'] += qte
            elif symb == "A":
                etat['stocks']['pommes'] += qte
            
            r, col = c['pos']
            etat['carte'][r][col] = "G" # Remettre le sol en état
            print(f" Récolte terminée ! +{qte} {c['type']} ajoutées au stock.")
        else:
            cultures_restantes.append(c)
    etat['cultures_actives'] = cultures_restantes

    # 2. Production automatique des bâtiments
    if etat['grange_finie'] and etat['tour'] % 2 == 0:
        etat['eau'] += 2
        print(" Grange : Production passive de +2 eau !")

    # 3. Événement aléatoire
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

    # Passage au tour suivant
    etat['tour'] += 1

# ==========================================
# CALCUL DU SCORE ET FIN DE PARTIE
# ==========================================
def calculer_score(etat, victoire):
    """
    Calcule et affiche le score final de la partie.
    """
    valeur_stocks = (
        etat['stocks']['fleurs'] * 6 +
        etat['stocks']['pdt'] * 8 +
        etat['stocks']['carottes'] * 11 +
        etat['stocks']['pommes'] * 15
    )
    score = etat['money'] + valeur_stocks
    bonus_victoire = 500 if victoire else 0
    bonus_tours = max(0, (MAX_TOURS - etat['tour']) * 10) if victoire else 0
    score_total = score + bonus_victoire + bonus_tours

    print("\n" + "=" * 60)
    print("                    RÉSUMÉ ET SCORE FINAL                    ")
    print("=" * 60)
    print(f" Statut final        : {'VICTOIRE ! 🎉' if victoire else 'DÉFAITE... ❌'}")
    print(f" Tours joués         : {etat['tour']} / {MAX_TOURS}")
    print(f" Seed de la partie   : {etat['seed_str']}")
    print(f" Argent final        : {etat['money']} €")
    print(f" Valeur des stocks   : {valeur_stocks} €")
    print(f" Bonus Victoire      : {bonus_victoire} pts")
    print(f" Bonus Rapidité      : {bonus_tours} pts")
    print("-" * 60)
    print(f" SCORE TOTAL FINAL   : {score_total} points")
    print("=" * 60 + "\n")

# ==========================================
# BOUCLE PRINCIPALE (MAIN)
# ==========================================
def main():
    """
    Fonction principale initialisant le jeu et exécutant la boucle de contrôle.
    """
    print("*" * 60)
    print("     BIENVENUE DANS LA SIMULATION DE FERME EN PYTHON (CLI)   ")
    print("*" * 60)

    # 1. Gestion du Seed
    seed_input = input("\nSouhaitez-vous saisir une seed (laisser vide pour aléatoire) ? : ").strip()
    if seed_input != "":
        try:
            seed_val = int(seed_input)
            random.seed(seed_val)
            seed_str = str(seed_val)
        except ValueError:
            random.seed(seed_input)
            seed_str = seed_input
    else:
        seed_val = random.randint(1000, 9999)
        random.seed(seed_val)
        seed_str = f"{seed_val} (auto)"

    # 2. Initialisation de l'état du jeu
    etat = {
        "money": MONEY_INITIAL,
        "eau": EAU_INITIALE,
        "tour": 1,
        "seed_str": seed_str,
        "reparations": 0,
        "grange_finie": False,
        "puit": False,
        "carte": initialiser_carte(GRID_SIZE),
        "stocks": {"fleurs": 0, "pdt": 0, "carottes": 0, "pommes": 0},
        "cultures_actives": []
    }

    # Chargement éventuel de fichiers JSON (sans module os)
    charger_fichiers_json()

    print(f"\nObjectif : Atteindre {OBJECTIF_MONEY} € avant la fin du tour {MAX_TOURS} !")

    # 3. Boucle du jeu
    partie_en_cours = True
    victoire = False
    choix = ""

    while partie_en_cours:
        afficher_etat(etat)
        text_puits = 'Récolter de l\'eau au puits (+1 Eau)' if etat['puit'] else 'Construire le puits (20€, débloqué au tour 8)'
        print("Menu des actions :")
        print("1. Planter une culture")
        print("2. Arroser / Jardiner (-1 Eau, pousse -1 tour)")
        print("3. Réparer la grange (5€ par étape, 3 étapes au total)")
        print(f"4. {text_puits}")
        print("5. Voir la carte et les détails de la ferme")
        print("6. Vendre les stocks de récoltes au marché")
        print("7. Terminer le tour")
        print("8. Quitter la partie")

        choix = input("\nEntrez votre choix (1-8) : ").strip()

        if choix == "1":
            action_planter(etat)
        elif choix == "2":
            action_jardiner_arroser(etat)
        elif choix == "3":
            action_reparer_grange(etat)
        elif choix == "4":
            action_construire_puits(etat)
        elif choix == "5":
            afficher_carte(etat['carte'])
        elif choix == "6":
            action_vendre_recoltes(etat)
        elif choix == "7":
            gerer_fin_de_tour(etat)
        elif choix == "8":
            print("\nVous avez abandonné la partie. À bientot !")
            partie_en_cours = False
            break
        else:
            print("\n Erreur : Choix invalide. Veuillez entrer un nombre entre 1 et 8.")

        # Vérification des conditions de victoire
        if etat['money'] >= OBJECTIF_MONEY:
            victoire = True
            partie_en_cours = False
            print("\n FÉLICITATIONS ! Vous avez atteint l'objectif financier !")

        # Vérification des conditions de défaite
        elif etat['tour'] > MAX_TOURS:
            victoire = False
            partie_en_cours = False
            print("\n TEMPS ÉCOULÉ ! Vous avez dépassé le nombre maximum de tours.")

    if choix != "8":
        calculer_score(etat, victoire)

if __name__ == "__main__":
    main()
