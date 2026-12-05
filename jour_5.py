print('partie 2 version 1')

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

def main_2(input) :

    # On utilise la pile pour l'ordre d'exploration
    pile = []
    # On l'initialise :
    for bouton in input :
        pile.append({'valeur' : 0 , 'bouton' : bouton})

    # On utilise le set pour savoir ce qu'on a déjà exploré comme valeurs
    set = {}
    #On l'initialise :
    set.add(0)

    print_debug('main_2', {0 : 'pile initiale : ', 1 : pile, 2 : 'set initiale : ', 3 : set})

    while len(pile) != 0 :

        calcul_suivant = pile.pop()
        ancienne_valeur = calcul_suivant['valeur']
        bouton = calcul_suivant['bouton']
        nouvelle_valeur = interpreteur(bouton, ancienne_valeur)

        print_debug('main_2', {0 : 'ancienne valeur:', 1 : ancienne_valeur, 2: 'bouton:', 3 : bouton, 4 :'nouvelle valeur : ', 5 : nouvelle_valeur})

        if nouvelle_valeur not in set :
            print_debug('main_2', {0: 'on n\'a pas encore déjà exploré cette valeur'})

            if nouvelle_valeur < 10000 :
                print_debug('main_2', {0 : 'on a bien ', 1 : nouvelle_valeur, 2 :'<10000'})
                print_debug('main_2', {0 :'on ajoute les couples nouvelle valeur / bouton à la pile'})

                # On met à jour la pile et le set
                for bouton in input :
                    pile.append({'valeur': nouvelle_valeur, 'bouton' : bouton})
                set.add(nouvelle_valeur)

            else :
                print_debug('main_2', {0 : 'cependant, ', 1 : nouvelle_valeur, 2 :'>=10000'})

        else :
            print_debug('main_2', {0 :'nouvelle valeur dejà traitée, on ne fait rien'})

        print_debug('main_2', {0 : 'Taille de la pile : ', 1 : len(pile)})

    compteur = 0
    for element in set :
        compteur += element

    main_2.set = set

    return(compteur)
