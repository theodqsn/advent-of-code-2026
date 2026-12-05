print('partie 1 version 2')

import numpy as np

def debug(liste_noms):
    #supprimer tous les attributs de debug
    vars(debug).clear()
    #Vu print_debug, par defaut pas d'attribut => pas de debug
    for nom in liste_noms :
        setattr(debug, nom, True)

def print_debug(condition, dico_a_print):
    if getattr(debug, condition, False) : #Par defaut, pas de debug
        for cle in dico_a_print :
            print(dico_a_print[cle])

def extraire_input(path_input):
    with open(path_input, 'r') as f :
        input = f.read().split()
        return input

def interpreteur(bouton, valeur):
    # valeur est un entier 
    entiers = {'0','1','2','3','4','5','6','7','8','9'}

    # Cas 1 ( [A] ou [A->B])
    if bouton[1] in entiers :

        # Cas 1.1, c'est un [A]
        if bouton[2] == ']' :
            version_string = str(valeur)
            version_string += bouton[1]
            valeur  = int(version_string)
            return valeur

        # Cas 1.2, c'est un [A->B]
        else :
            a = bouton[1]
            b = bouton[4]
            version_string = str(valeur)
            nouvelle_version_string =''
            for car in version_string :
                ajout = car
                if car == a :
                    ajout = b
                nouvelle_version_string += ajout
            valeur = int(nouvelle_version_string)
            return(valeur)

    # Cas 2 ([*])
    elif bouton[1] == '*' :
        nouvelle_valeur = valeur * int(bouton[2])
        return(nouvelle_valeur)

    # Cas 3 ([/])
    elif bouton[1] == '/' :
        nouvelle_valeur = int( valeur / int(bouton[2]) )
        return(nouvelle_valeur)

    # Cas 4 ([oct])
    elif bouton[1] == 'o' :
        nouvelle_valeur_string = oct(valeur)[2:]
        nouvelle_valeur = int(nouvelle_valeur_string)
        return(nouvelle_valeur)

    # Cas 5 ([bksp])
    elif bouton[1] == 'b' :
        valeur_string = str(valeur)

        if valeur_string in entiers :
            return(0)

        else :
            nouvelle_valeur_string = valeur_string[0: len(valeur_string) -1]
            nouvelle_valeur = int(nouvelle_valeur_string)
            return nouvelle_valeur

    # Cas 6 ([vide])
    else :
        return(valeur)

def sequenceur(indices, possibilites):
    sequence = []
    for e in indices :
        sequence.append(possibilites[e])
    return(sequence)

def main_1(input):
    valeur = 0
    possibilites = input
    possibilites.append('[vide]')
    l = len(possibilites)
    valeurs_arrivees_possibles = []

    for i in range(l):
        for j in range(l):
            for k in range(l):

                sequence  = sequenceur([i,j,k], possibilites)
                valeur = 0

                print_debug('main_1', {0 : "On essaie la sequence, ", 1: sequence})

                for bouton in sequence :

                    valeur = interpreteur(bouton, valeur)

                    print_debug('main_1', {0: bouton, 1 : 'nouvelle valeur : ', 2 : valeur})

                valeurs_arrivees_possibles.append({'valeur' :valeur, 'sequence': sequence})

    resultats_brut = [ e['valeur'] for e in valeurs_arrivees_possibles]
    resultats_brut_array = np.array(resultats_brut)
    resultat_net = np.unique(resultats_brut_array)

    main_1.resultats_net = resultat_net
    main_1.full_resultats = valeurs_arrivees_possibles

    return(np.sum(resultat_net))



