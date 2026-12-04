print(" partie 1 version 2 ")

def extraire_input(input):
    with open(input, "r") as f:
        return f.read().splitlines()

def egalite(seq1, seq2):
    flag = True
    if len(seq1) != len(seq2):
        return False
    for i in range(len(seq1)):
        if seq1[i] != seq2[i] and seq1[i] != '?' and seq2[i] != '?':
            flag = False
            return flag
    return flag

def check_validite(proposition, sequence):
    generalisation_proposition = []
    for i in range(len(sequence)):
        generalisation_proposition.append(proposition[i % len(proposition)])
    return egalite(generalisation_proposition, sequence)

def possibilite_suivante(lettres): 
    #lettres est une liste ordonnee des lettres sensées remplacer les ? de même indice
    #possibilite_suivante sert à enumerer en base 6 essentiellement
    # ordre = roygbv
    dico = {'r':0, 'o':1, 'y':2, 'g':3, 'b':4, 'v':5}
    for i in range(len(lettres)-1):
        if lettres[i] != 'v':
            valeur_lettre = dico[lettres[i]]
            lettres[i] =dico[valeur_lettre + 1]
            for j in range(i-1):
                lettres[j] = 'r'
            return lettres
    
def check_possibilites(proposition,sequence):
    proposition_brute = proposition
    indices_point_int = []
    for i in range(len(sequence)):
        if sequence[i] == '?':
            indices_point_int.append(i)

    #

def tester_une_ligne(sequence, debug = False):
    proposition = sequence[0]
    indice = 1
    while indice < len(sequence): 
        check_possibilites(proposition)
        if check_validite.candidat_trouve :
            proposition = check_validite.proposition
        else :
            indice += 1

    tester_une_ligne.cout  = indice
    tester_une_ligne.proposition = proposition
    return True

def main(input):
    cout_total = 0
    indice = 0
    for sequence in input : 
        if tester_une_ligne(sequence) :
            cout_total += tester_une_ligne.cout
        else : 
            print("impossible de trouver une sequence convenable pour la ligne : ", indice)
            print("la sequence est : ", sequence)
        indice += 1
    return cout_total