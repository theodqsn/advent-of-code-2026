print('partie 2 version 1')

def debug(liste_conditions):
    for nom in liste_conditions :
        setattr(debug, nom, True)

def print_debug(condition, liste_à_imprimer):
    if getattr(debug, condition, False):
        for e in liste_à_imprimer :
            print(e)

def extraire_input(path_input):
    with open(path_input, 'r') as f :
        lignes = f.read().splitlines()

    input_propre = []    

    for ligne in lignes :
        decoupe = ligne.split('-')
        sommet = decoupe[0]
        voisins = decoupe[1]
        liste_voisins = voisins.split(',')
        element_propre = {'sommet' : sommet, 'voisins' : liste_voisins}
        input_propre.append(element_propre)

    return(input_propre)

class sommet :
    def __init__(self, nom):
        self.nom = nom
        self.voisins = None

def in_liste(element, liste):
    for e in liste :
        if e == element :
            return(True)
    return(False)

def elargir_input(input):
    # On crée un grand dico clé : sommet, valeur : voisins pour "centraliser" toutes les infos
    dico ={}
    for ligne in input :
        sommet = ligne['sommet']
        voisins = ligne['voisins']

        # on commence par compléter à la ligne de sommet
        if sommet not in dico.keys():
            dico[sommet] = []
        for voisin in voisins :
            if not in_liste(voisin, dico[sommet]): #c'est moche en complexité mais c'est pas grave, on a au plus 4 voisins 
                dico[sommet].append(voisin)

        # Ensuite, on regarde aux lignes des voisins 
        for voisin in voisins :
            if voisin not in dico.keys():
                dico[voisin]= [sommet]
            else :
                if not in_liste(sommet, dico[voisin]):
                    dico[voisin].append(sommet)

    return(dico)

# On fait ensuite un algo de parcourt de graphe :
#  on commence à un coin (degré 2), qu'on choisit en haut à gauche par convention
# On parcourt un bord (degré 3), on dit que c'est dans le sens trigo
#Si on connait le coord de 2 voisins, on connait les coord du sommet (on a deux choix mais on espere en eliminer avec les sommets déjà trouvés)
# On n'a pas vraiment besoin de la classe sommet avec input elargi
import copy
import numpy as np

def construire_cote(graph, point_initial,coord_point_initial, matrice_graph, direction_accroissement, set_visites) :
    #but : compléter matrice graph

    # On commence à un coin
    actuel = point_initial
    set_visites.add(actuel)
    coord_actuelles = coord_point_initial
    matrice_graph[coord_point_initial[0]][coord_point_initial[1]] = actuel
    print_debug('construire_cote', ['on est arrivés au debut du côté', 'coin initial : ', point_initial, 'coordonées initiales : ', coord_actuelles ])

    #On suit un bord
    flag = True
    while flag :

        # Si on trouve un voisin de degré 2, c'est le coin on s'arrête
        a_un_deg_2 = False
        # *si on trouve un voisin de degré 3 et qu'il n'y a pas de voisin de degré 2, on continue
        a_un_deg_3 = False

        for voisin in graph[actuel]:

            deg_voisin = len(graph[voisin])

            if deg_voisin == 2 and not voisin == point_initial :

                coord_actuelles = coord_actuelles + direction_accroissement
                flag == False 
                coin_final = voisin
                actuel = coin_final
                a_un_deg_2 = True

                print_debug('construire_cote', ['on est arrivés au bout du coté', 'coin final : ', coin_final, 'coordonées finales : ', coord_actuelles ])

                matrice_graph[coord_actuelles[0]][coord_actuelles[1]] = coin_final
                set_visites.add(coin_final)
                construire_cote.coin_final = coin_final

                break

            if deg_voisin == 3 and not voisin in set_visites and not a_un_deg_3 :

                print_debug('construire_cote', ['on a trouvé un candidat de degré 3', voisin ])    

                a_un_deg_3 = True 
                candidat_deg_3 = voisin
                # on continue au cas où on trouve un degré 2 (devrait pas arriver mais bon)


        if not a_un_deg_3 and not a_un_deg_2:
            construire_cote.set = set_visites
            construire_cote.matrice = matrice_graph
            raise Exception(f"on n'a pas trouvé comment continuer après {actuel} en coordonnées {coord_actuelles}. Voir construire_cote.set et construire_cote.matrice ")

        if a_un_deg_2 :

            construire_cote.set = set_visites
            construire_cote.matrice = matrice_graph
            # On a dejà mis la matrice et le set à jour, plus rien besoin de faire
            return(True)

        if a_un_deg_3 :

            actuel = candidat_deg_3
            coord_actuelles += direction_accroissement
            matrice_graph[coord_actuelles[0]][coord_actuelles[1]] = actuel
            set_visites.add(actuel)

            print_debug('construire_cote', [f'on ajoute le candidat de degre 3 {actuel} aux coordonnées {coord_actuelles}'])

def coord_calculables(sommet, graph, set_visites, matrice_graph):
    # Dans les appels, sommet est forcement de degré effectif au plus 2
    # On va chercher 2 sommets voisins déjà traités
    liste_voisins_visites =[]
    voisins = graph[sommet]

    for voisin in voisins :
        if voisin in set_visites:
            liste_voisins_visites.append(voisin)
        if len(liste_voisins_visites) >= 2 :
            break

    voisin_1, voisin_2 = liste_voisins_visites[0], liste_voisins_visites[1]
    for i, e in enumerate(matrice_graph):
        for j,f in enumerate(e):
            if f == voisin_1:
                coord_voisin_1 = [i,j]
            if f == voisin_2 :
                coord_voisin_2 = [i,j]

    print_debug('coord_calculables', [f'on a trouvé les coordonnées des voisins, {coord_voisin_1} et {coord_voisin_2}'])
    
    x_1, y_1 = coord_voisin_1
    x_2, y_2 = coord_voisin_2

    if x_1 == x_2 or y_1 == y_2 :
        nouvelles_coord = [int(0.5*x_1+ 0.5*x_2),int(0.5*y_1 + 0.5*y_2)]
        coord_calculables.coordonnees = nouvelles_coord
        print_debug('coord_calculables', [f'on est dans le cas milieu, voisin 1 : {coord_voisin_1}, {voisin_1}, voisin 2 : {coord_voisin_2}, {voisin_2}'])
        return True

    if matrice_graph[x_1][y_2] is None and matrice_graph[x_2][y_1] is None:

        print_debug('coord_calculables', [f' il est impossible de décider, deux emplacements sont possibes'])
        coord_calculables.coordonnees = None
        return(False)

    elif matrice_graph[x_1][y_2] is not None and matrice_graph[x_2][y_1] is not None:

        print_debug('coord_calculables', [f' bizarre, les deux emplacements sont déjà pris. On a mal géré le set_visites'])
        coord_calculables.coordonnees = None
        coord_calculables.matrice_graph = matrice_graph
        print(f'voisin 1 : {coord_voisin_1}, {voisin_1}')
        print(f'voisin 2 : {coord_voisin_2}, {voisin_2}')
        raise Exception("on s'arrête donc")
        return(False)

    elif matrice_graph[x_1][y_2] is None and matrice_graph[x_2][y_1] is not None:

        print_debug('coord_calculables', [f' une seule possibilité, en {x_1} {y_2}'])
        coord_calculables.coordonnees = [x_1,y_2]
        return(True)

    elif matrice_graph[x_1][y_2] is not None and matrice_graph[x_2][y_1] is None:

        print_debug('coord_calculables', [f' une seule possibilité, en {x_2} {y_1}'])
        coord_calculables.coordonnees = [x_2, y_1]
        return(True)

    else :
        raise Exception('je vois pas dans quel cas on est')

def completer_trous(graph, matrice_graph, set_visites):
    # On se crée un dico de "degré effectif = 2" (ie seulement deux voisins sont intouchés)
    # à chaque fois qu'on ajoute un sommet au graph, diminue le degré effectif de ses voisins
    # on parcourt la liste de degré effectif = 2 pour trouver ceux qu'on peut placer maintenant
    deg_eff_2 = {} # on a les même clés/valeur que dans  graphe
    deg_eff = {} #un dico pour suivre le degré effectif de chacun
    pile =[]

    #on initialise deg_eff
    for sommet in graph.keys() :

        deg_a_priori = len(graph[sommet])
        deg_eff[sommet] = deg_a_priori

    for sommet_visite in set_visites :

        voisins = graph[sommet_visite]
        for voisin in voisins :
            deg_eff[voisin] = deg_eff[voisin] - 1
            if deg_eff[voisin] <= 2 and not voisin in set_visites :
                if voisin not in deg_eff_2.keys():
                    deg_eff_2[voisin] = graph[voisin]

    completer_trous.deg_eff_init = copy.deepcopy(deg_eff)
    completer_trous.deg_eff_2_init = copy.deepcopy(deg_eff_2)
    print_debug('completer_trous', ['on a fini d\'initialiser deg eff. On peut le récuperer à completer_trou.deg_eff_init (idem deg_eff_2_init)'])

    while not len(graph.keys()) == len(set_visites) :

        completer_trous.set_visites = set_visites
        completer_trous.pile = pile
        completer_trous.deg_eff_2 = deg_eff_2
        completer_trous.deg_eff = deg_eff

        if len(pile) == 0 :

            # On doit reremplir la pile
            print_debug('completer_trous', [f'on reremplie la pile'])
            for sommet in deg_eff_2.keys():

                print_debug('completer_trous', [f'on essaie {sommet} ' ])

                if sommet not in set_visites and coord_calculables(sommet, graph, set_visites, matrice_graph) :
                    coord = coord_calculables.coordonnees 
                    dico = {'sommet' : sommet, 'coordonnees' : coord}
                    pile.append(dico)

                    print_debug('completer_trous', [f'concluant'])

                else :

                    print_debug('completer_trous', [f'pas concluant'])
            print_debug('completer_trous', [f'pile {pile}'])


        else :

            dico_actuel = pile.pop()
            actuel = dico_actuel['sommet']
            coord_actuelles = dico_actuel['coordonnees']
            set_visites.add(actuel)
            matrice_graph[coord_actuelles[0]][coord_actuelles[1]] = actuel

            # On fait baisser le degré effectif de ses voisins
            voisins = graph[actuel]
            for voisin in voisins:
                deg_eff[voisin] = deg_eff[voisin] - 1
                if deg_eff[voisin] <= 2 :
                    if voisin not in deg_eff_2.keys() and not voisin in set_visites:
                        deg_eff_2[voisin] = graph[voisin]


            print_debug('completer_trous', [f'on a ajouté le sommet {actuel} aux coordonnées {coord_actuelles} car la pile n\'était pas vide' ])

import math

def construire_graph(input_elargi):

    graph = copy.deepcopy(input_elargi)

    #on utilise un set pour savoir ce qu'on a visite
    set_visites = set()

    nombre_total = len(input_elargi)
    print(f'nombre total de sommets : {nombre_total}')

    largeur = int(math.sqrt(nombre_total))
    matrice_graph = [[None for i in range(largeur)] for j in range(largeur)]

    # Pour commencer à construire les côtés, on cherche un sommet de degré 2 qui sera en haut à droite
    for candidat in graph.keys():
        deg_candidat = len(graph[candidat])
        if deg_candidat == 2 :
            haut_droite = candidat

    #coté haut
    coordonnees_hd = np.array([0, largeur -1])
    direction_g = np.array([0,-1])
    construire_cote(graph, haut_droite, coordonnees_hd, matrice_graph, direction_g, set_visites)

    print_debug('construire_graph', [f'on a fini le coté haut'])

    #côté gauche
    haut_gauche = construire_cote.coin_final
    coordonnees_hg = np.array([0, 0])
    direction_b = np.array([1,0])
    construire_cote(graph, haut_gauche, coordonnees_hg, matrice_graph, direction_b, set_visites)

    print_debug('construire_graph', [f'on a fini le coté gauche'])

    # côté bas
    bas_gauche = construire_cote.coin_final
    coordonnees_bg = np.array([largeur - 1, 0])
    direction_d = np.array([0,1])
    construire_cote(graph, bas_gauche, coordonnees_bg, matrice_graph, direction_d, set_visites)

    print_debug('construire_graph', [f'on a fini le coté bas'])

    # côté droit
    bas_droite = construire_cote.coin_final
    coordonnees_bd = np.array([largeur - 1, largeur - 1])
    direction_h = np.array([-1,0])
    construire_cote(graph, bas_droite, coordonnees_bd, matrice_graph, direction_h, set_visites)

    print_debug('construire_graph', [f'on a fini le coté droit'])
    print_debug('construire_graph', matrice_graph)

    completer_trous(graph, matrice_graph, set_visites)

    print_debug('contruire_graph', [f'on a fini de compléter les trous'])
    print_debug('construire_graph', matrice_graph)

    milieu = largeur // 2
    construire_graph.valeur_milieu = matrice_graph[milieu][milieu]
    construire_graph.matrice_graph = matrice_graph
    return(matrice_graph)

def rotation(matrice):
    longueur = len(matrice)
    nouvelle_matrice = [ [None for i in range(longueur)] for j in range(longueur)]
    for x in range(longueur):
        for y in range(longueur):
            nouvelle_matrice[longueur-y-1][ x] = matrice[x][y]

    return(nouvelle_matrice)

def symetrie(matrice):
    longueur= len(matrice)
    nouvelle_matrice = [ [None for i in range(longueur)] for j in range(longueur)]
    for x in range(longueur):
        for y in range(longueur):
            nouvelle_matrice[x][ longueur-y-1] = matrice[x][y]
    return(nouvelle_matrice)

def decodeur(matrice, sequence) :
    matrice_actuelle = copy.deepcopy(matrice)
    for car in sequence : 
        if car == 's' :
            matrice_actuelle = symetrie(matrice_actuelle)

        if car == 'r' :
            matrice_actuelle = rotation(matrice_actuelle)

    return(matrice_actuelle)

def check_matrice(matrice):
    # On commence par calculer dilatation 
    nouvelles_coord_1 = np.array([47,30])
    nouvelles_coord_2 = np.array([29,59])
    nouvelles_coord_3 = np.array([56,35])

    for i,e in enumerate(matrice):
        for j,f in enumerate(e):
            
            if f =='1':                
                anciennes_coord_1 = np.array([i,j])
                print(f'on a trouvé 1 à {anciennes_coord_1}')
            if f =='2':
                anciennes_coord_2 = np.array([i,j])
                print(f'on a trouvé 2 à {anciennes_coord_2}')
            if f =='3':
                anciennes_coord_3 = np.array([i,j])
                print(f'on a trouvé 3 à {anciennes_coord_3}')

    dilatation = np.linalg.norm(nouvelles_coord_1 - nouvelles_coord_2) / np.linalg.norm(anciennes_coord_1 - anciennes_coord_2)

    pos_rel_2_1 = dilatation*(anciennes_coord_2 - anciennes_coord_1)  
    pos_rel_3_1 = dilatation*(anciennes_coord_3 - anciennes_coord_1)  
    if np.array_equal(pos_rel_2_1, (nouvelles_coord_2 - nouvelles_coord_1) ) and np.array_equal(pos_rel_3_1 , (nouvelles_coord_3 - nouvelles_coord_1) ):

        print(f"on a trouvé la bonne orientation")
        print(f'dilatation : {dilatation}')
        translation = nouvelles_coord_1 - dilatation*anciennes_coord_1
        print(f'translation: {translation}')
        check_matrice.dilatation = dilatation
        check_matrice.translation = translation
        return True

    return(False)

def main_2(matrice) :

    for s in ['v', 's'] :
        for r in ['v', 'r', 'rr', 'rrr']:
            sequence = s+r
            print(f'on essaie la sequence {sequence}')
            nouvelle_matrice = decodeur(matrice, sequence)

            if check_matrice(nouvelle_matrice): 
                print(f'on a trouvé, pour la sequence {sequence}')

                # point dans nouvelle coord = ancienne_coord*dilatation + translation
                dilatation = check_matrice.dilatation
                translation = check_matrice.translation
                break

    for i,e in enumerate(nouvelle_matrice) :
        for j,f in enumerate(e) :
            if f == '2026':
                anciennes_coord = np.array([i,j])
                nouvelles_coord = anciennes_coord*dilatation + translation
                return(nouvelles_coord)

    


