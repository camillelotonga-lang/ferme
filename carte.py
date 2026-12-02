"""
carte.py - Gestion et affichage de la grille 2D de la ferme (sans le module os).
"." = case libre, "#" = terre occupée par une plantation, "W" = puits.
"""


def initialiser_carte(taille=5):
    """Cree une grille taille x taille entièrement libre."""
    return [["." for _ in range(taille)] for _ in range(taille)]


def agrandir_carte(carte):
    """Ajoute une colonne et une ligne libres (la carte passe de n à n+1)."""
    for ligne in carte:
        ligne.append(".")
    carte.append(["." for _ in range(len(carte[0]))])


def afficher_carte(carte):
    print("\n--- CARTE DE LA FERME ---")
    taille = len(carte[0])
    print("    " + " ".join(str(c) for c in range(taille)))
    print("   " + "-" * (taille * 2 + 1))
    for r_idx, ligne in enumerate(carte):
        print(f"{r_idx} | " + " ".join(ligne) + " |")
    print("   " + "-" * (taille * 2 + 1))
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
