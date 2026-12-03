def initialiser_carte(taille):
    #carte 5x5 au début
    return [["." for i in range(taille)] for i in range(taille)]
    carte[0][0]= "G"
def agrandir_carte(carte):
    #aggrandir la carte de 1 ligne et 1 colonne
    for ligne in carte:
        ligne.append(".")
    carte.append(["." for _ in range(len(carte[0]))])


def afficher_carte(carte):
    print("\n")
    taille = len(carte[0])
    print("    " + " ".join(str(c) for c in range(taille)))
    print("Légende : . = case libre, # = terre occupée (plantation 3x1), W = puits\n")


def trouver_case_libre(carte, preferee=(4, 4)):
    """Retourne la case préférée si libre, sinon la première case libre, sinon None."""
    r, c = preferee
    if r < len(carte) and c < len(carte[0]) and carte[r][c] == ".":
        return preferee
    for i, ligne in enumerate(carte):
        for j, val in enumerate(ligne):
            if val == ".":
                return (i, j)
    return None
