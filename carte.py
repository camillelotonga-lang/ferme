def initialiser_carte(taille=5):
    carte = [["." for i in range(taille)] for j in range(taille)]
    for r in range(2):
        for c in range(3):
            carte[r][c] = "G"
    return carte
def afficher_carte(carte):
   print("\n... CARTE ...")
    for l in carte:
        print(" ".join(l))
    print("........................")
    print("Légende : . = Libre | G = Grange | # = Parterre (3x1) | P = Puits\n")

def placer_parterre_3x1(carte):
   #Pour placer 3x1 de parterre, faut des cases côte à côte
    for r in range(len(carte)):
        for c in range(len(carte[r]) - 2):
            if carte[r][c] == "." and carte[r][c+1] == "." and carte[r][c+2] == ".":
                carte[r][c] = "#"
                carte[r][c+1] = "#"
                carte[r][c+2] = "#"
                return (r, c)
    return None

def liberer_parterre_3x1(carte, pos):
    #quand recoltes finies, le champ est à nouveau libre
    r, c = pos
    if 0 <= r < len(carte) and 0 <= c <= len(carte[r]) - 3:
        carte[r][c] = "."
        carte[r][c+1] = "."
        carte[r][c+2] = "."

def placer_puits(carte):
    for r in range(len(carte)):
        for c in range(len(carte[r])):
            if carte[r][c] == ".":
                carte[r][c] = "P"
                return True
    return False

def agrandir_carte(carte):
    for l in carte:
        l.append(".")
    nouvelle_largeur = len(carte[0])
    carte.append(["." for i in range(nouvelle_largeur)])
    for z in carte:
        z.append(".")
    nouvelle_largeur = len(carte[0])
    carte.append(["." for i in range(nouvelle_largeur)])
