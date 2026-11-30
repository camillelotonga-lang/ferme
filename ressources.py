"""
ressources.py - Gestion de l'argent, de l'eau, des stocks et des ventes sans le module os.
"""

VALEURS_VENTE = {
    "fleurs": 6,
    "pdt": 8,
    "carottes": 11,
    "pommes": 15
}

def afficher_etat(etat, max_tours=50, objectif_money=250):
    """
    Affiche l'etat courant des ressources et batiments.
    """
    statut_grange = "Complète (+2 eau/2t)" if etat['grange_finie'] else f"En réparation ({etat['reparations']}/3)"
    statut_puits = "Construit" if etat['puit'] else "Non construit"

    print("=" * 60)
    print(f" TOUR {etat['tour']} / {max_tours} | Seed : {etat['seed_str']}")
    print(f" Argent : {etat['money']} € / {objectif_money} € | Eau : {etat['eau']} unités")
    print(f" Grange : {statut_grange} | Puits : {statut_puits}")
    stocks_str = ", ".join([f"{k.capitalize()}: {v}" for k, v in etat['stocks'].items()])
    print(f" Stocks récoltés : {stocks_str}")
    print("=" * 60)

def action_vendre_recoltes(etat):
    """
    Vend l'ensemble des stocks au marche.
    """
    total_valeur = 0
    print("\n--- MARCHÉ & CLIENTS ---")
    if sum(etat['stocks'].values()) == 0:
        print(" Vos stocks sont vides. Récoltez des produits avant de pouvoir vendre !")
        return

    for prod, qte in etat['stocks'].items():
        if qte > 0:
            prix_unit = VALEURS_VENTE.get(prod, 5)
            val = qte * prix_unit
            print(f"- {qte} x {prod} = {val}€")
            total_valeur += val
            etat['stocks'][prod] = 0

    etat['money'] += total_valeur
    print(f" Vente effectuée avec succès ! Vous gagnez +{total_valeur}€.")
