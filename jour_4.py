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

def tester_une_ligne(sequence, debug = False):
    proposition = sequence[0]
    indice = 1
    while not check_validite(proposition, sequence):
        if debug:
            print("proposition : ", proposition)
        if indice >= len(sequence):
            return False
        proposition += sequence[indice]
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