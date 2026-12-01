"""
carte.py - Gestion et affichage de la grille 2D de la ferme sans le module os.
"""

def initialiser_carte(taille=5):
    """
    Cree une grille 2D de taille x taille.
    Initialise la zone cultivable ("G") et la terre brute (".").
    """
    carte = [["." for _ in range(taille)] for _ in range(taille)]
    for r in range(2):
        for c in range(3):
            carte[r][c] = "G"
    return carte

def afficher_carte(carte):
    """
    Affiche la carte 2D dans le terminal avec les coordonnees.
    """
    print("\n--- CARTE DE LA FERME ---")
    taille = len(carte[0])
    header = "    " + " ".join([str(c) for c in range(taille)])
    print(header)
    print("   " + "-" * (taille * 2 + 1))
    for r_idx, ligne in enumerate(carte):
        print(f"{r_idx} | " + " ".join(ligne) + " |")
    print("   " + "-" * (taille * 2 + 1))
    print("Légende : G = Sol cultivable, . = Terre brute, F = Fleurs, P = Pdt, C = Carottes, A = Pommes, W = Puits\n")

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
