"""
ressources.py - Affichage de l'état, ventes aux acheteurs et score (sans le module os).
"""
import random
from ferme import TYPES_CULTURES, PRODUITS_ANIMAUX

# Prix et noms de tous les produits vendables (stocks : flw, pdt, car, pom, egg, lait)
VALEURS_VENTE = {c['stock']: c['valeur'] for c in TYPES_CULTURES.values()}
NOMS_PRODUITS = {c['stock']: c['nom'] for c in TYPES_CULTURES.values()}
for _cle, _p in PRODUITS_ANIMAUX.items():
    VALEURS_VENTE[_cle] = _p['valeur']
    NOMS_PRODUITS[_cle] = _p['nom']

# Numéro choisi par un acheteur -> produit
ORDRE_PRODUITS = ["pdt", "pom", "car", "flw", "egg", "lait"]


def afficher_etat(etat, max_tours=50, objectif_money=500, actions_max=1):
    cfg = etat['batiments']['grange']
    if not etat['grange_finie']:
        statut_grange = f"En réparation ({etat['reparations']}/{cfg['etapes_max']})"
    else:
        statut_grange = f"Niveau {etat['niveau_grange']}/{cfg['niveau_max']}" + (" + animaux" if etat['animaux'] else "")
    statut_puits = "Construit" if etat['puit'] else "Non construit"
    taille = len(etat['carte'])

    print("=" * 60)
    print(f" TOUR {etat['tour']} / {max_tours} | Seed : {etat['seed_str']} | Actions : {etat['actions']}/{actions_max}")
    print(f" Argent : {etat['money']} € / {objectif_money} € | Eau : {etat['eau']} unités | Carte : {taille}x{taille}")
    print(f" Grange : {statut_grange} | Puits : {statut_puits}")
    print(" Stocks : " + ", ".join(f"stock_{k}: {v}" for k, v in etat['stocks'].items()))
    if etat['cultures_actives']:
        print(" Plantations (pousse restante) :")
        for c in etat['cultures_actives']:
            print(f"   - {c['type']} en {c['pos']} : pousse {c['pousse']} | {c['sans_eau']} tour(s) sans eau")
    else:
        print(" Plantations : aucune")
    print("=" * 60)


def valeur_stocks(etat):
    return sum(q * VALEURS_VENTE.get(p, 0) for p, q in etat['stocks'].items())


def ventes(etat):
    """
    Dernière phase du tour : un nombre aléatoire (1 à 3) d'acheteurs arrivent.
    Chacun choisit un numéro (1 à 6) qui correspond à un produit et veut 1 à 3 unités.
    On vérifie le stock correspondant ; s'il est suffisant, le joueur choisit o/n.
    """
    print("\n***Des acheteurs potentiels arrivent !***")
    nb_acheteurs = random.randint(1, 3)
    for i in range(nb_acheteurs):
        numero = random.randint(1, len(ORDRE_PRODUITS))
        produit = ORDRE_PRODUITS[numero - 1]
        nb = random.randint(1, 3)
        prix = VALEURS_VENTE[produit]
        stock = etat['stocks'][produit]
        print(f"\nAcheteur {i+1} : produit n°{numero} ({NOMS_PRODUITS[produit]}), "
              f"{nb} unité(s) à {prix}€ = {nb * prix}€.")

        if stock < nb:
            print(f" Stock insuffisant (stock_{produit} : {stock}, demandé : {nb}). L'acheteur repart.")
            continue

        reponse = ""
        while reponse not in ("o", "n"):
            reponse = input(f" Vendre {nb} x {produit} pour {nb * prix}€ ? (o/n) : ").strip().lower()
        if reponse == "o":
            etat['stocks'][produit] -= nb
            etat['money'] += nb * prix
            print(f" Vente conclue ! +{nb * prix}€ (stock_{produit} : {etat['stocks'][produit]}).")
        else:
            print(" Vous refusez la vente. L'acheteur repart.")


def calculer_score(etat, victoire, max_tours=50):
    """Score = argent + valeur des stocks + (si victoire) 500 + 10 par tour économisé."""
    stocks = valeur_stocks(etat)
    bonus_victoire = 500 if victoire else 0
    bonus_tours = max(0, (max_tours - etat['tour']) * 10) if victoire else 0
    total = etat['money'] + stocks + bonus_victoire + bonus_tours

    print("\n" + "=" * 60)
    print("                RÉSUMÉ ET SCORE FINAL")
    print("=" * 60)
    print(f" Statut final      : {'VICTOIRE !' if victoire else 'DÉFAITE...'}")
    print(f" Tour atteint      : {min(etat['tour'], max_tours)} / {max_tours}")
    print(f" Seed              : {etat['seed_str']}")
    print(f" Argent final      : {etat['money']} €")
    print(f" Valeur des stocks : {stocks} €")
    print(f" Bonus victoire    : {bonus_victoire} pts")
    print(f" Bonus rapidité    : {bonus_tours} pts")
    print("-" * 60)
    print(f" SCORE TOTAL       : {total} points")
    print("=" * 60 + "\n")
    return total
    
