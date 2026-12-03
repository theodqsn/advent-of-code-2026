print("version 2")

def extraire_input(input):
    with open(input, 'r') as f:
        lignes = f.readlines()
    return lignes 

def validation_carre(origine, longueur, carte) : 
    x_0 = origine[0]
    y_0 = origine[1]
    x_1 = x_0 + longueur
    y_1 = y_0 + longueur
    A = carte[x_0][y_0]
    B = carte[x_0][y_1]
    C = carte[x_1][y_0]
    D = carte[x_1][y_1]
    if A == B == C == D== '#' :
        print([origine, longueur])
        return True
    else :
        return False
def check_total(carte) : 
    compteur = 0
    for longueur in range(1, len(carte)):
        for i in range(len(carte)-longueur):
            for j in range(len(carte)-longueur):
                if validation_carre((i,j), longueur, carte) :
                    compteur += 1
    return compteur