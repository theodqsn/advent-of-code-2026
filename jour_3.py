print("version 5 partie 2")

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

def hauteur(x,y, base):
    #permet de différencier les carrés
    return x*base + y

def check_coor_legit(A, B, C, D, base_x, base_y) :
    if A[0] < 0 or A[0] >= base_x or A[1] < 0 or A[1] >= base_y :
        return False
    if B[0] < 0 or B[0] >= base_x or B[1] < 0 or B[1] >= base_y :
        return False
    if C[0] < 0 or C[0] >= base_x or C[1] < 0 or C[1] >= base_y :
        return False
    if D[0] < 0 or D[0] >= base_x or D[1] < 0 or D[1] >= base_y :
        return False
    return True

import numpy as np
def validation_carre_rot(origine, candidat, carte, debug = False) : 
    # origine est le plus bas
    # candidat est le deuxieme plus bas
    v_base  = np.array(candidat) - np.array(origine)
    v_orth = np.array([-v_base[1], v_base[0]])
    coor_A = np.array(origine)
    coor_B = coor_A + v_base
    coor_C_candidat_1 = coor_B + v_orth
    coor_C_candidat_2 = coor_B - v_orth
    coor_D_candidat_1 = coor_A + v_orth
    coor_D_candidat_2 = coor_A - v_orth
    h_c_1 = hauteur(coor_C_candidat_1[0], coor_C_candidat_1[1], len(carte))
    h_c_2 = hauteur(coor_C_candidat_2[0], coor_C_candidat_2[1], len(carte))
    h_d_1 = hauteur(coor_D_candidat_1[0], coor_D_candidat_1[1], len(carte))
    h_d_2 = hauteur(coor_D_candidat_2[0], coor_D_candidat_2[1], len(carte))
    if h_c_1 > h_c_2 :
        coor_C = coor_C_candidat_1
        h_c = h_c_1
    else :
        coor_C = coor_C_candidat_2
        h_c = h_c_2
    if h_d_1 > h_d_2 :
        coor_D = coor_D_candidat_1
        h_d = h_d_1
    else :
        coor_D = coor_D_candidat_2
        h_d = h_d_2

    h_a = hauteur(coor_A[0], coor_A[1], len(carte))
    h_b = hauteur(coor_B[0], coor_B[1], len(carte))

    if debug :
        print("origine : ", origine)
        print("candidat : ", candidat)
        print("coor_A : ", coor_A)
        print("coor_B : ", coor_B)
        print("coor_C : ", coor_C)
        print("coor_D : ", coor_D)
        print("h_a : ", h_a)
        print("h_b : ", h_b)
        print("h_c : ", h_c)
        print("h_d : ", h_d)
        print("v_base : ", v_base)
        print("v_orth : ", v_orth)

    if h_a > h_b or h_a > h_c or h_a > h_d or h_b > h_c or h_b > h_d:
        return False
    else :
        if check_coor_legit(coor_A, coor_B, coor_C, coor_D, len(carte), len(carte[0])) :
            if carte[coor_A[0]][coor_A[1]] == '#' and carte[coor_B[0]][coor_B[1]] == '#' and carte[coor_C[0]][coor_C[1]] == '#' and carte[coor_D[0]][coor_D[1]] == '#':
                print([origine, candidat])
                return True
        else :
            return False

def check_total_rot(carte) :
    compteur = 0
    for i in range(len(carte)):
        for j in range(len(carte)):
            if carte[i][j] == '#' :
                origine = (i,j)
                for k in range(i,len(carte)):
                    for l in range(len(carte)):
                        if carte[k][l] == '#' and (k,l) != origine:
                            candidat = (k,l)
                            if validation_carre_rot(origine, candidat, carte) :
                                compteur += 1
    return compteur