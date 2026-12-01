def initialiser_carte(taille=5):
    #Pour créer une carte 5x5 avec 2x3 pris par "G" et les terres innocupées par "."
    carte = [["." for _ in range(taille)] for _ in range(taille)]
    for r in range(2):
        for c in range(3):
            carte[r][c] = "G"
    return carte

def afficher_carte(carte):
    #affichage de carte avec coord
    print("\n... CARTE DE LA FERME ...")
    taille = len(carte[0])
    tete = "    " + " ".join([str(c) for c in range(taille)])
    print(tete)
    print("Légende : G = Grange, . = Terre libre, F = Fleurs, P = Pdt, C = Carottes, O = Pommes, U = Puits\n")

def trouver_case_libre(carte, preferee=(4, 4)):
    """Retourne la case préférée si libre, sinon la première case libre, sinon None."""
    r, c = preferee
    if carte[r][c] in [".", "G"]:
        return preferee
    for i, ligne in enumerate(carte):
        for j, val in enumerate(ligne):
            if val in [".", "G"]:
                return (i, j)
    return None
