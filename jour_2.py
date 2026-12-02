print("version 3")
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
            print("tour : ", compteur_tours  )
            print("caractère actuel : ", actuel)
            print("nouveau caractère : ", c)
        compteur_tours += 1

    parcourir.distance = distance
    parcourir.compteur_tours = compteur_tours

def compter_lettres(programme) : 
    compteur = {'r' : 0, 'o' : 0, 'y' : 0, 'g' : 0, 'b' : 0, 'v' : 0}
    for c in programme :
        compteur[c] += 1
    return(compteur)

def rearranger(programme) : 
    solution = ['r', 'v', 'b', 'g', 'y', 'o']
    compteur = compter_lettres(programme)
    programme_rearrange = ""
    for c in solution : 
        programme_rearrange += c * compteur[c]
    rearranger.programme_rearrange = programme_rearrange
    return(programme_rearrange)