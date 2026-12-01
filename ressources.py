VALEURS_VENTE = {
    "fleurs": 6,
    "pdt": 8,
    "carottes": 11,
    "pommes": 15
}

def afficher_etat(etat, max_tours=50, objectif_money=500):
   if etat['grange_finie']:
        statut_grange = f"Niveau {etat['grange_niveau']}"
        if etat['grange_niveau'] >= 4:
            statut_grange += "+2 laits & 2 oeufs"
    else:
        statut_grange = f"En réparation ({etat['reparations']}/3)"

    statut_puits = "Construit" if etat['puit'] else "Non construit"
    statut_animaux = "Achetés" if etat['animaux_achetes'] else "Non achetés (dès tour 3)"

    print("=" * 85)
    print(f" TOUR {etat['tour']} | Seed : {etat['seed_str']}")
    print(f" Argent : {etat['argent']} € / {objectif_money} € | Eau : {etat['eau']} unités")
    print(f" Grange : {statut_grange} | Puits : {statut_puits}")
    print(f" Stockages -> flw : {etat['stock_flw']} | pdt : {etat['stock_pdt']} | carr : {etat['stock_carr']} | pom : {etat['stock_pom']} | oeufs : {etat['stock_oeufs']} | lait : {etat['stock_lait']}")
    print("=" * 85)

def action_vendre_recoltes(etat):
   total_valeur = 0
    print("\n... MONEY TIME ...\n")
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
