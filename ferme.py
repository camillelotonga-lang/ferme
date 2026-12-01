"""
ferme.py - Actions sur la ferme : plantation 3x1, arrosage, grange (réparation,
niveaux, animaux), puits, extension de la carte, pousse et récolte.

Chaque action du joueur retourne True si elle a été effectuée
(elle consomme alors une action du tour), False sinon.
"""
from carte import trouver_case_libre, agrandir_carte

LARGEUR_PLANTATION = 3          # une plantation occupe 3 cases (1 ligne x 3 colonnes)
JOURS_SANS_EAU_MAX = 3          # après 3 tours sans arrosage, la pousse augmente de 1

TYPES_CULTURES = {
    "a": {"nom": "Fleurs", "stock": "flw", "cout": 10, "pousse": 2, "rendement": 6, "valeur": 6},
    "b": {"nom": "Pommes de terre", "stock": "pdt", "cout": 15, "pousse": 4, "rendement": 6, "valeur": 8},
    "c": {"nom": "Carottes", "stock": "car", "cout": 15, "pousse": 3, "rendement": 6, "valeur": 11},
    "d": {"nom": "Pommes", "stock": "pom", "cout": 20, "pousse": 6, "rendement": 6, "valeur": 15}
}

# Produits de la grange (pas plantés, produits par les animaux)
PRODUITS_ANIMAUX = {
    "egg": {"nom": "Oeufs", "valeur": 5},
    "lait": {"nom": "Lait", "valeur": 7}
}


def action_planter(etat):
    """Plante une culture sur 3 cases consécutives d'une ligne (marquées #)."""
    taille = len(etat['carte'])
    print("\n--- CHOIX DE LA CULTURE ---")
    for key, it in TYPES_CULTURES.items():
        print(f"{key}) {it['nom']} : Coût: {it['cout']}€ | Pousse: {it['pousse']} tours | "
              f"Rendement: {it['rendement']} x {it['valeur']}€")

    choix = input("Votre choix (a/b/c/d ou entrée pour annuler) : ").strip().lower()
    if choix not in TYPES_CULTURES:
        print("Action annulée ou option invalide.")
        return False

    culture = TYPES_CULTURES[choix]
    if etat['money'] < culture['cout']:
        print(f" Solde insuffisant ! Il faut {culture['cout']}€ (vous avez {etat['money']}€).")
        return False

    print(f"La plantation occupe {LARGEUR_PLANTATION} cases à droite de la case de départ.")
    saisie_r = input(f"Ligne (0 à {taille-1}) : ").strip()
    saisie_c = input(f"Colonne de départ (0 à {taille-LARGEUR_PLANTATION}) : ").strip()
    if not (saisie_r.isdigit() and saisie_c.isdigit()):
        print(" Erreur : entrez des nombres entiers positifs valides.")
        return False
    r = int(saisie_r)
    c = int(saisie_c)
    if not (0 <= r < taille and 0 <= c <= taille - LARGEUR_PLANTATION):
        print(" Position hors de la carte (la plantation doit tenir sur 3 cases) !")
        return False
    for j in range(c, c + LARGEUR_PLANTATION):
        if etat['carte'][r][j] != ".":
            print(f" La case ({r}, {j}) est déjà occupée !")
            return False

    etat['money'] -= culture['cout']
    for j in range(c, c + LARGEUR_PLANTATION):
        etat['carte'][r][j] = "#"
    etat['cultures_actives'].append({
        "type": culture['nom'],
        "stock": culture['stock'],
        "pos": (r, c),
        "pousse": culture['pousse'],
        "sans_eau": 0,
        "arrose": False,
        "rendement": culture['rendement'],
    })
    print(f" Succès ! {culture['nom']} plantée(s) en ({r}, {c}) à ({r}, {c+2}). (-{culture['cout']}€)")
    return True


def action_jardiner_arroser(etat):
    """Arrose toutes les plantations : -1 eau, pousse -1 de plus, compteur 'sans eau' remis à 0."""
    if len(etat['cultures_actives']) == 0:
        print(" Aucune plantation à arroser.")
        return False
    if etat['eau'] <= 0:
        print(" Plus d'eau ! Construisez le puits ou attendez la pluie.")
        return False

    etat['eau'] -= 1
    for c in etat['cultures_actives']:
        if c['pousse'] > 0:
            c['pousse'] -= 1
        c['arrose'] = True
    print(" Arrosage effectué ! La pousse de toutes les plantations avance de 1 tour (-1 eau).")
    return True


def action_grange(etat):
    """Grange : d'abord 3 étapes de réparation, puis montée de niveau (animaux au niveau 4)."""
    cfg = etat['batiments']['grange']

    if not etat['grange_finie']:
        if etat['money'] < cfg['cout_etape']:
            print(f" Solde insuffisant ! Une étape de réparation coûte {cfg['cout_etape']}€.")
            return False
        etat['money'] -= cfg['cout_etape']
        etat['reparations'] += 1
        print(f" Travaux : grange réparée à {etat['reparations']}/{cfg['etapes_max']}. (-{cfg['cout_etape']}€)")
        if etat['reparations'] >= cfg['etapes_max']:
            etat['grange_finie'] = True
            etat['niveau_grange'] = 1
            etat['dernier_niveau'] = etat['tour']
            print(" Grange entièrement réparée : niveau 1 !")
        return True

    if etat['niveau_grange'] >= cfg['niveau_max']:
        print(" La grange est déjà au niveau maximum.")
        return False
    prochain = etat['dernier_niveau'] + cfg['delai_niveau']
    if etat['tour'] < prochain:
        print(f" Prochain niveau possible au tour {prochain} (tour actuel : {etat['tour']}).")
        return False
    if etat['money'] < cfg['cout_niveau']:
        print(f" Solde insuffisant ! Le niveau coûte {cfg['cout_niveau']}€.")
        return False

    etat['money'] -= cfg['cout_niveau']
    etat['niveau_grange'] += 1
    etat['dernier_niveau'] = etat['tour']
    print(f" Grange niveau {etat['niveau_grange']} ! (-{cfg['cout_niveau']}€)")
    if etat['niveau_grange'] >= cfg['niveau_animaux'] and not etat['animaux']:
        etat['animaux'] = True
        print(f" Animaux débloqués ! +{cfg['oeufs']} oeufs et +{cfg['laits']} laits tous les "
              f"{cfg['frequence_tours']} tours.")
    return True


def action_construire_puits(etat):
    """Construit le puits (à partir du tour de déblocage) ou puise de l'eau."""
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

    gain = cfg.get('eau_puisee_par_action', 1)
    etat['eau'] += gain
    print(f" Vous puisez de l'eau (+{gain} eau).")
    return True


def action_agrandir_ferme(etat):
    """Agrandit la carte (+1 ligne, +1 colonne) dès le tour 10, puis tous les 10 tours."""
    cfg = etat['batiments']['ferme']
    if etat['tour'] < cfg['tour_premiere_extension']:
        print(f" L'agrandissement est possible dès le tour {cfg['tour_premiere_extension']}.")
        return False
    derniere = etat['derniere_extension']
    if derniere is not None and etat['tour'] < derniere + cfg['intervalle_tours']:
        print(f" Prochain agrandissement possible au tour {derniere + cfg['intervalle_tours']}.")
        return False
    if etat['money'] < cfg['cout_extension']:
        print(f" Solde insuffisant ! L'agrandissement coûte {cfg['cout_extension']}€.")
        return False

    etat['money'] -= cfg['cout_extension']
    agrandir_carte(etat['carte'])
    etat['derniere_extension'] = etat['tour']
    n = len(etat['carte'])
    print(f" La ferme s'agrandit ! Nouvelle carte : {n} x {n}. (-{cfg['cout_extension']}€)")
    return True


def faire_pousser_et_recolter(etat):
    """
    Fin de tour : la pousse de chaque plantation diminue de 1. Après 3 tours sans
    arrosage, elle augmente de 1. À 0, la plantation est récoltée dans le stock
    et les 3 cases redeviennent libres.
    """
    restantes = []
    for c in etat['cultures_actives']:
        c['pousse'] = max(0, c['pousse'] - 1)

        if c['arrose']:
            c['sans_eau'] = 0
        else:
            c['sans_eau'] += 1
            if c['sans_eau'] >= JOURS_SANS_EAU_MAX:
                c['pousse'] += 1
                c['sans_eau'] = 0
                print(f" Manque d'eau : {c['type']} en {c['pos']} prend 1 tour de retard.")
        c['arrose'] = False

        if c['pousse'] == 0:
            etat['stocks'][c['stock']] += c['rendement']
            r, col = c['pos']
            for j in range(col, col + LARGEUR_PLANTATION):
                etat['carte'][r][j] = "."
            print(f" Récolte ! +{c['rendement']} {c['type']} ajoutés au stock.")
        else:
            restantes.append(c)
    etat['cultures_actives'] = restantes


def produire_animaux(etat):
    """Fin de tour : production des animaux (oeufs et laits) tous les 2 tours."""
    cfg = etat['batiments']['grange']
    if etat['animaux'] and etat['tour'] % cfg['frequence_tours'] == 0:
        etat['stocks']['egg'] += cfg['oeufs']
        etat['stocks']['lait'] += cfg['laits']
        print(f" Grange : +{cfg['oeufs']} oeufs et +{cfg['laits']} laits produits !")



