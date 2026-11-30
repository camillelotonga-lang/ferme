"""
ferme.py - Gestion des actions sur la ferme (plantation, arrosage, grange, puits) sans le module os.
"""

TYPES_CULTURES = {
    "a": {"nom": "Fleurs", "symbole": "flw", "cout": 10, "pousse": 2, "eau_requise": 1, "rendement": 6, "valeur": 6},
    "b": {"nom": "Pommes de terre", "symbole": "pdt", "cout": 15, "pousse": 4, "eau_requise": 1, "rendement": 6, "valeur": 8},
    "c": {"nom": "Carottes", "symbole": "car", "cout": 15, "pousse": 3, "eau_requise": 2, "rendement": 6, "valeur": 11},
    "d": {"nom": "Pommes", "symbole": "pom", "cout": 20, "pousse": 6, "eau_requise": 2, "rendement": 6, "valeur": 15}
}

def action_planter(etat, grid_size=5):
    """
    Gere le choix et le placement d'une culture sur la carte.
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

    try:
        r = int(input(f"Ligne (0 à {grid_size-1}) : ").strip())
        c = int(input(f"Colonne (0 à {grid_size-1}) : ").strip())
        if not (0 <= r < grid_size and 0 <= c < grid_size):
            print(" Coordonnées hors limites de la carte !")
            return
    except ValueError:
        print(" Erreur : Veuillez entrer des nombres entiers valides pour la position.")
        return

    if etat['carte'][r][c] not in [".", "G"]:
        print(" Cette case est déjà occupée !")
        return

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
    Accélère la pousse des cultures en consommant de l'eau.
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
    Avance les travaux de réparation de la grange.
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
    Construit le puits (après le tour 8 pour 20€) ou puise de l'eau.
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
        etat['carte'][4][4] = "W"
        print(" Le Puits a été construit avec succès en (4, 4) ! (-20€)")
        print(" Vous pouvez maintenant puiser de l'eau chaque jour.")
    else:
        etat['eau'] += 1
        print(" Vous avez puisé de l'eau dans le puits (+1 eau).")
