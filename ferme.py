
from carte import trouver_case_libre

TYPES-CULTURES = {
    "a": {"nom": "Fleurs", "symbole": "F", "cout": 10, "pousse": 2, "eau_pousse": 1, "rendement": 6, "valeur": 6},
    "b": {"nom": "Pommes de terre", "symbole": "P", "cout": 15, "pousse": 4, "eau_pousse": 1, "rendement": 6, "valeur": 8},
    "c": {"nom": "Carottes", "symbole": "C", "cout": 15, "pousse": 3, "eau_pousse": 2, "rendement": 6, "valeur": 11},
    "d": {"nom": "Pommes", "symbole": "O", "cout": 20, "pousse": 6, "eau_pousse": 2, "rendement": 6, "valeur": 15}
}

def action_planter(etat, grid_size=5):
    #emplacement des parterre sur carte au choix
    print("\n... CHOIX DES CULTURES ...")
   for key, it in TYPES_CULTURES.items():
        print(f"{key}) {it['nom']} : Coût: {it['cout']}€ | Eau: {it['eau_requise']} | "
              f"Pousse: {it['pousse']} tours | Rendement: {it['rendement']} x {it['valeur']}€")

    choix = input("Votre choix (a/b/c/d ou entrée pour annuler) : ").strip().lower()
    if choix not in TYPES_CULTURES:
        print("Action annulée ou option invalide.")
        return False

    culture = TYPES-CULTURES[choix]
    if etat['money'] < culture['cout']:
        print(f" Solde insuffisant ! Il te faut {culture['cout']}€ (tu as {etat['money']}€).")
        return False
    if etat['eau'] < culture['eau_requise']:
        print(f" Pas assez d'eau ! Il faut {culture['eau_requise']} eau (vous en avez {etat['eau']}).")
        return False
     saisie_r = input(f"Ligne (0 à {grid_size-1}) : ").strip()
    saisie_c = input(f"Colonne (0 à {grid_size-1}) : ").strip()
    if not (saisie_r.isdigit() and saisie_c.isdigit()):
        print(" Erreur : entrez des nombres entiers positifs valides.")
        return False
    r = int(saisie_r)
    c = int(saisie_c)
    if not (0 <= r < grid_size and 0 <= c < grid_size):
        print(" Coordonnées hors limites de la carte !")
        return False

    if etat['carte'][r][c] != [".", "G"]:
        print(" Cette case est déjà occupée !")
        return False

 etat['money'] -= culture['cout']
    etat['eau'] -= culture['eau_requise']
    etat['carte'][r][c] = culture['symbole']
    etat['cultures_actives'].append({
        "type": culture['nom'],
        "stock": culture['stock'],
        "symbole": culture['symbole'],
        "pos": (r, c),
        "tours_restants": culture['pousse'],
        "rendement": culture['rendement'],
    })
    print(f" Succès ! {culture['nom']} plantée en ({r}, {c}). "
          f"(-{culture['cout']}€, -{culture['eau_requise']} eau)")
    return True

def action_jardiner_arroser(etat):
    # donne -1 en eau mais toutes les culture gagne +1 tour de pousse 
    if len(etat['cultures_actives']) == 0:
        print(" Aucune culture à arroser")
        return False
    if etat['eau'] <= 0:
        print(" Plus d'eau disponible ! Pensez à construire le puits ou réparer la grange.")
        return False

    etat['eau'] -= 1
    for c in etat['cultures_actives']:
        if c['tours_restants'] > 0:
            c['tours_restants'] -= 1
    print(" Arrosage effectué ! Le temps de pousse de toutes vos cultures a été réduit de 1 tour.( -1 en eau )")
    return True 

def action_reparer_grange(etat):
    # avance une etape de la reparartion de la grange 
    cfg = etat['batiments']['grange']
    if etat['grange_finie']:
        print(" La grange est déjà entièrement réparée !")
        return False
    if etat['money'] < cfg['cout_etape']:
        print(f" Solde insuffisant ! La réparation coûte {cfg['cout_etape']}€.")
        return False

    etat['money'] -= cfg['cout_etape']
    etat['reparations'] += 1
    print(f" Travaux avancés : grange à {etat['reparations']}/{cfg['etapes_max']}. (-{cfg['cout_etape']}€)")
    if etat['reparations'] >= cfg['etapes_max']:
        etat['grange_finie'] = True
        print(f" Grange réparée ! Elle produira +{cfg['bonus_eau']} eau tous les {cfg['frequence_tours']} tours.")
    return True

def action_construire_puits(etat):
    # construction d'un puit ( à partir du tour de débloquage ) ou puise de l'eau
   cfg = etat['batiments']['puits']
    if not etat['puit']:
        if etat['tour'] < cfg['tour_deblocage']:
            print(f" Le puits sera débloqué au tour {cfg['tour_deblocage']} (tour actuel : {etat['tour']}).")
            return False
        if etat['money'] < cfg['cout_construction']:
            print(f" Solde insuffisant ! Le puits coûte {cfg['cout_construction']}€.")
            return False
        case = trouver_case_libre(etat['carte'], (4, 4))
        if case is None:
            print(" Plus aucune case libre pour construire le puits !")
            return False

        etat['money'] -= cfg['cout_construction']
        etat['puit'] = True
        etat['carte'][case[0]][case[1]] = cfg.get('symbole_carte', 'W')
        print(f" Puits construit en {case} ! (-{cfg['cout_construction']}€)")
        return True

    gain = cfg.get('eau_puisee_par_action', cfg.get('eau_puisee', 1))
    etat['eau'] += gain
    print(f" Vous puisez de l'eau (+{gain} eau).")
    return True

def faire_pousser_et_recolter(etat):
    """Fin de tour : les cultures poussent ; les cultures mûres sont récoltées."""
    restantes = []
    for c in etat['cultures_actives']:
        c['tours_restants'] -= 1
        if c['tours_restants'] <= 0:
            etat['stocks'][c['stock']] += c['rendement']
            r, col = c['pos']
            etat['carte'][r][col] = "G"
            print(f" Récolte ! +{c['rendement']} {c['type']} ajoutés au stock.")
        else:
            restantes.append(c)
    etat['cultures_actives'] = restantes

def produire_batiments(etat):
    """Fin de tour : production passive de la grange."""
    cfg = etat['batiments']['grange']
    if etat['grange_finie'] and etat['tour'] % cfg['frequence_tours'] == 0:
        etat['eau'] += cfg['bonus_eau']
        print(f" Grange : production passive de +{cfg['bonus_eau']} eau !")


