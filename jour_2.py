#roygbv
dico = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}

def lire_fichier(path) :
    with open(path, 'r') as f :
        programme = f.read()
    return(programme)

def parcourir(programme): 
    distance = 0
    actuel = 'r'
    compteur_tours = 0
    for c in programme : 
        if c in dico.keys() : 
            nouvelle_position = dico[c]
            actuelle_position = dico[actuel]
            if nouvelle_position == actuelle_position :
                distance += 6
            else : 
                distance += (nouvelle_position - actuelle_position) % 6
            actuel = c
            
        else : 
            print("Caractère non reconnu")
            print()
        compteur_tours += 1

    parcourir.distance = distance
    parcourir.compteur_tours = compteur_tours