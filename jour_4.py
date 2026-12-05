print(" partie 2 version 5")
def debug_gen(bool=False, suivant = False, test_hypotheses = False, main_2 = False):
    debug_gen.bool = bool
    debug_gen.suivant = suivant
    debug_gen.test_hypotheses = test_hypotheses
    debug_gen.main_2 = main_2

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
    inverse_dico = 'roygbv'
    i = 0
    while i < (len(lettres)):

        if debug_gen.suivant :
            print("lettre actuelle : " , lettres[i]  )

        if lettres[i] != 'v':
            valeur_lettre = dico[lettres[i]]
            if debug_gen.suivant: 
                print("valeur lettre : ", valeur_lettre)
            lettres[i] = inverse_dico[valeur_lettre+1]

            if debug_gen.suivant :
                print("nouvelle lettre : " , lettres[i]  )
                print("on renvoie donc la version incrémentée")

            for j in range(i):
                lettres[j] = 'r'

            possibilite_suivante.fini = False
            return lettres
        
        else : 
            i+=1

    possibilite_suivante.fini = True
    return lettres
    
def completer_verifier_proposition(proposition_brute,sequence):
    # Pour une proposition donnee avec des ? , on va tester toutes les possibilites de remplacement des ? par les lettres r,o,y,g,b,v
 
    # On commence par identifier les indices des ? dans la proposition brute
    indices_point_int = []
    for i in range(len(proposition_brute)):
        if proposition_brute[i] == '?':
            indices_point_int.append(i)

    nb_pts_int = len(indices_point_int)
    lettres = ['r']*nb_pts_int
    flag = True 

    if debug_gen.bool :
        print("on entre dans la boucle d'esseyage de remplaçage des ? par des lettres")

    while flag:

        #sachant lettres, on fabrique une proposition
        proposition = list(proposition_brute)
        if debug_gen.bool:
                print("proposition brute ", proposition_brute )
                print("indice points ",indices_point_int)


        for i in range(nb_pts_int):
            proposition[indices_point_int[i]] = lettres[i]

        if debug_gen.bool:
            print('proposition ', proposition)
            print('lettres ', lettres)

        #si elle fonctionne, on la garde et on sort de la boucle
        if check_validite(proposition, sequence):
            if debug_gen.bool:
                print("on a trouvé une solution")
                print("proposition solution :", proposition)
                print("sequence solution : ", sequence)
            completer_verifier_proposition.candidat_trouve = True
            completer_verifier_proposition.proposition = proposition
            return True

        #sinon on passe à la suivante
        if debug_gen.bool : 
            print("la solution d'avant n'avait pas marché")
            print("anciennes lettres : ", lettres)

        lettres = possibilite_suivante(lettres)

        if debug_gen.bool :
            print("nouvelles lettres : ", lettres)

        
        # Si on a épuisé toutes les possibilités, on sort de la boucle
        if possibilite_suivante.fini:
            if debug_gen.bool :
                print("on a essayé toutes les possibilités, on sort de la boucle  d'esseyage de remplaçage des ? par des lettres")
            flag = False

    completer_verifier_proposition.candidat_trouve = False
    completer_verifier_proposition.proposition = None
        
    
def tester_une_ligne(sequence):
    proposition = sequence[0]
    indice = 1
    flag = True
    while indice < len(sequence) and flag: 

        #Si on trouve une proposition qui fonctionne en remplaçant les ? par des lettres, on la garde et on sort de la boucle
        completer_verifier_proposition(proposition, sequence)
        if completer_verifier_proposition.candidat_trouve :
            proposition = completer_verifier_proposition.proposition
            flag = False
        else :

        # Sinon on ajoute la lettre suivante de la sequence à la proposition et on continue
            proposition += sequence[indice]
            indice+=1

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

def check_contradiction(indice, valeur, longueur, sequence):
    fixe = valeur
    for i in range(len(sequence)//longueur) :
        ind = i*longueur + indice
        variable = sequence[ind]
        if variable != fixe and variable != '?':
            return True

    return False

def test_hypotheses(longueur, sequence) :
    # On suppose que la chaîne solution fait une longueur fixée. Pour chaque point d'interrogation, on verifie si il y a une contradiction. Si pas de contradiction, on garde.
    proposition_brute = sequence[0:longueur]
    if debug_gen.test_hypotheses:
        print("on test comme hypothèse la longueur : ", longueur)
        print("ça nous donne une proposition pour l'instant : " ,proposition_brute)

    for indice, car in enumerate(proposition_brute):

        if debug_gen.test_hypotheses :
            print("On regarde la lettre n° ", indice, " du mot ", proposition_brute)
            print("c'est ", proposition_brute[indice])

        if car == '?':

            on_a_trouve = False

            if debug_gen.test_hypotheses :
                print("c'est un ?, on essaie de remplacer : ")

            for car_altern in 'roygbv' :

                if debug_gen.test_hypotheses:
                    print("par ", car_altern)

                if not check_contradiction(indice,car_altern,longueur,sequence ) :

                    #proposition_brute[indice] = car_altern
                    proposition_brute = proposition_brute[0:indice] + car_altern + proposition_brute[indice + 1:]
                    on_a_trouve = True

                    if debug_gen.test_hypotheses :
                        print("ça a fonctionné ")
                        print("voici la proposition actuelle : ", proposition_brute)

                    break

                if debug_gen.test_hypotheses:
                    print("ça n'a pas fonctionné")
            
            if not on_a_trouve :
                if debug_gen.test_hypotheses :
                    print("pour le caractère : ", indice, " où on a un ?, on n'a pas trouvé de remplacement satisfaisant")
                return False
            else :
                if debug_gen.test_hypotheses :
                    print('on peut passer au caractère suivant')


        else :
            if debug_gen.test_hypotheses:
                print("on check si il y a une contradiction")   

            if not check_contradiction(indice, car, longueur, sequence):
                if debug_gen.test_hypotheses:
                    print("il n'y a pas de contradictions, on peut continuer")

            else :
                if debug_gen.test_hypotheses:
                    print("il y a une contradiction, cette hypothese ne peut pas fonctionner")

                return(False)

    if debug_gen.test_hypotheses:
        print("On n'a trouvé aucune contradiction")
        print("notre proposition finale est ", proposition_brute)
    return(True)


def main_2(sequence):
    for longueur in range(1, len(sequence)):
        if debug_gen.main_2 :
            print("on essaie avec la longueur : ", longueur)

        if test_hypotheses(longueur, sequence) :

            if debug_gen.main_2 :
                print("on a trouvé une solution")

            return(longueur)

        else :
            if debug_gen.main_2 :
                        print("on n'a pas toruvé de solution")





