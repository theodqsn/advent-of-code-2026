import numpy as np

def debug(liste_noms):
    vars(debug).clear()
    for nom in liste_noms:
        setattr(debug, nom, True)

def print_debug(nom , liste_a_print):
    if getattr(debug, nom, False) :
        for e in liste_a_print:
            print(e)

def extraire_input(path_input):
    propre = []
    compteur_id = 0

    with open(path_input, 'r') as f :
        brut = f.read().splitlines()
    
    for ligne in brut :
        pre, post = ligne.split(' is ')

        # cas at
        if post[0]== 'a':
            coord_x_str, coord_y_str = (post[3:]).split(',')
            coord = np.array([float(coord_x_str), float(coord_y_str)])
            element = {'sommet' : pre, 'commande' : 'at', 'coordonnees' : coord , 'id' : compteur_id}
            propre.append(element)

        # cas between
        if post[0] == 'b':
            _,sommet_1, _, sommet_2 = post.split(' ')
            element = {'sommet' : pre, 'commande': 'between', 'sommet_1' : sommet_1, 'sommet_2': sommet_2 , 'id' : compteur_id}
            propre.append(element)

            # et aussi les deux inversions
            compteur_id += 1
            element = {'sommet': sommet_1, 'commande' : 'prolongement', 'externe' : sommet_2, 'interne': sommet, 'id' :compteur_id }
            propre.append(element)
            compteur_id += 1
            element = {'sommet': sommet_2, 'commande' : 'prolongement', 'externe' : sommet_1, 'interne': sommet, 'id' : compteur_id }
            propre.append(element)

        # cas +-
        if post[0] == '+' or post[0] == '-':
            coord_str, _,  sommet = post.split(' ')
            coord_x_str, coord_y_str = coord_str.split(',')
            coord  = np.array([float(coord_x_str), float(coord_y_str)]) 
            element = { 'sommet' : pre, 'commande': '+-', 'deplacement': coord, 'source': sommet , 'id' : compteur_id}
            propre.append(element)

            compteur_id +=1

            # Et aussi l'autre sens
            element_inverse = { 'sommet' : sommet, 'commande': '+-', 'deplacement': -coord, 'source': pre , 'id' : compteur_id}
            propre.append(element_inverse)

        compteur_id += 1

    return(propre)

def extraire_input_alt(path_input):
    propre = []
    compteur_id = 0

    with open(path_input, 'r') as f :
        brut = f.read().splitlines()
    
    for ligne in brut :
        pre, post = ligne.split(' is ')

        # cas at
        if post[0]== 'a':
            coord_x_str, coord_y_str = (post[3:]).split(',')
            coord = np.array([float(coord_x_str), float(coord_y_str)])
            element = {'sommet' : pre, 'commande' : 'at', 'coordonnees' : coord , 'id' : compteur_id}
            propre.append(element)

        # cas between
        if post[0] == 'b':
            _,sommet_1, _, sommet_2 = post.split(' ')
            element = {'sommet' : pre, 'commande': 'between', 'sommet_1' : sommet_1, 'sommet_2': sommet_2 , 'id' : compteur_id}
            propre.append(element)

        # cas +-
        if post[0] == '+' or post[0] == '-':
            coord_str, _,  sommet = post.split(' ')
            coord_x_str, coord_y_str = coord_str.split(',')
            coord  = np.array([float(coord_x_str), float(coord_y_str)]) 
            element = { 'sommet' : pre, 'commande': '+-', 'deplacement': coord, 'source': sommet , 'id' : compteur_id}
            propre.append(element)

        compteur_id += 1

    return(propre)

class Famille :
    def __init__(self, element):
        self.sommet = element['sommet']
        self.element = element
        self.valide = False
        self.commande = element['commande']
        self.id = element['id']
        self.enfants = []

    def init_enfants(self,dico_sommets):
        # dico_sommet est de la forme clé : sommet, valeur : Noeud
        #on a besoin que les enfants soient déjà dans dico_sommet

        if self.commande == 'at' :
            self.enfants = []

        if self.commande == '+-' :
            sommet_a_trouver = self.element['source']
            self.enfants = [dico_sommets[sommet_a_trouver]]

        if self.commande == 'between' :
            sommet_1 = self.element['sommet_1']
            sommet_2 = self.element['sommet_2']
            self.enfants= [dico_sommets[sommet_1], dico_sommets[sommet_2]]

        if self.commande == 'prolongement' :
            interne = self.element['interne']
            externe = self.element['externe']
            self.enfants = [dico_sommets[interne], dico_sommets[externe]]

class Noeud:
    def __init__(self, sommet) :
        self.sommet = sommet
        self.valide = False
        self.familles = []
        self.famille_valide =None

def ajouter_noeud(input_propre, dico_sommets, sommet, pile):

    #on recupère l'élément 
    for e in input_propre :
        if e['sommet'] == sommet :
            element = e
            id = element['id']
            print_debug('ajouter_noeud', [f'on a récupéré un élément correspondant', element])            
    
            # On commence par ajouter le noeud vide. Possible qu'il y soit déjà: 
            print_debug('ajouter_noeud', [f'on veut ajouter le noeud {sommet}'])
            if sommet in dico_sommets.keys():
                noeud = dico_sommets[sommet]
                est_deja_dedans = True
                print_debug('ajouter_noeud', [f'il est déjà présent dans notre dico '])
                
                print_debug('ajouter_noeud', [f'on regarde si la famille qu\'on vient de tirer est déjà dedans, elle a l\'id {element['id']}'])
                id_tiree = element['id']
                deja_presente = False
                for famille in noeud.familles:
                    if famille.id == id_tiree :
                        deja_presente = True
                        break

                if not deja_presente :
                    print_debug('ajouter_noeud', [f' famille pour l\' instant absente, on l\'ajoute'])
                    nouvelle_famille = Famille(element)
                    noeud.familles.append(nouvelle_famille)

                else :
                    print_debug('ajouter_noeud', [f'famille déjà présente'])


            else :
                est_deja_dedans = False
                noeud = Noeud(sommet)
                famille = Famille(element)
                noeud.familles.append(famille)
                dico_sommets[sommet] = noeud
                print_debug('ajouter_noeud', [f'pas déjà présent dans le dico, on l\'ajoute, ainsi que la famille {famille}'] )


            # On ajoute ses enfants vides
            commande = element['commande']
            if commande == 'at' :
                enfants = []        

            if commande == '+-' :
                sommet_a_trouver = element['source']
                enfants = [sommet_a_trouver]

            if commande == 'between' :
                sommet_1 = element['sommet_1']
                sommet_2 = element['sommet_2']
                enfants= [sommet_1, sommet_2]

            if commande == 'prolongement' :
                sommet_interne = element['interne']
                sommet_externe = element['externe']
                enfants = [sommet_interne, sommet_externe]



            print_debug('ajouter_noeud', [f'on ajoute ses enfants {enfants} au dico'])
            for enfant in enfants :
                if not enfant in dico_sommets.keys():
                    dico_sommets[enfant] = Noeud(enfant)
                
            # On relie les enfants au Noeud
            print_debug('ajouter_noeud', [f'Maintenant que ses enfants sont dans le dico on peut les relier au Noeud'])
            # On retrouve la bonne famille : 
            for famille in dico_sommets[sommet].familles :
                if famille.id == id :
                    bonne_famille = famille
                    break
            
            bonne_famille.init_enfants(dico_sommets)

            # On ajoute les enfants à la pile (vu que pour l'instant ils sont là mais pas reliés à leurs enfants)
            for enfant in enfants :
                pile.append(enfant)

    print_debug('ajouter_noeud', [f'fin de recherche de l\'element'])

def construire_arbre(input_propre):
    visites = set()
    pile = ['X']
    dico_sommets = {}

    while len(pile) > 0 :
        sommet_a_ajouter = pile.pop()
        if sommet_a_ajouter not in visites :
            visites.add(sommet_a_ajouter)
            print_debug('construire_arbre', [f'on ajoute le noeud correspondant à {sommet_a_ajouter}'])
            ajouter_noeud(input_propre,dico_sommets, sommet_a_ajouter, pile )
            print_debug('construire_arbre', [f'après cet ajout, voici à quoi ressemble la pile : ', f'{pile}'])
            if len(pile) == 0 :
                print_debug('construire_arbre', [f'la pile est vide, on a fini de construire l\'arbre'])
        else :
            print_debug('construire_arbre', [f'on était déjà tombé sur le sommet {sommet_a_ajouter}'])
    return(dico_sommets)

def in_liste(elem, liste):
    for e in liste :
        if e == elem :
            return(True)
    return(False)
        
def check_valide(noeud, pile) :
    #si le noeud est calculable, renvoie True. Sinon, ajoute les enfants non valides à la pile et renvoie false
    une_famille_est_valide = False
    for famille in noeud.familles :
        if famille.valide or len(famille.enfants) == 0 :
            noeud.famille_valide = famille
            return True
        else :
            tous_valides = True
            for enfant in famille.enfants :
                if not enfant.valide :
                    tous_valides = False
                    if  not in_liste(enfant, pile) :
                        pile.append(enfant) #J'ai peur qu'on ajoute des enfants dont on ne peut pas calculer la validité, et qui nous bloquent
            if tous_valides :
                noeud.famille_valide = famille
                famille.valide  = True
                return(True)
    return(une_famille_est_valide)
                
def calcul_coord(noeud, dico_resolus) :
    # Prend un noeud valide, va chercher les valeurs de ses enfants et calcule sa valeur
    if noeud.famille_valide.commande == 'at' :
         coord = noeud.famille_valide.element['coordonnees']
         sommet = noeud.famille_valide.element['sommet']
         noeud.valide = True
         dico_resolus[sommet] = coord

    elif noeud.famille_valide.commande == 'between' :
        sommet = noeud.sommet
        sommet_1 = noeud.famille_valide.element['sommet_1']
        sommet_2 = noeud.famille_valide.element['sommet_2']
        coord_1 = dico_resolus[sommet_1]
        coord_2 = dico_resolus[sommet_2]
        coord = (coord_1 + coord_2)/2
        noeud.valide = True
        dico_resolus[sommet] = coord

    elif noeud.famille_valide.commande == '+-':
        sommet = noeud.sommet
        source = noeud.famille_valide.element['source']
        coord_source = dico_resolus[source]
        deplacement = noeud.famille_valide.element['deplacement']
        coord = coord_source + deplacement 
        noeud.valide = True
        dico_resolus[sommet] = coord

    elif noeud.famille_valide.commande == 'prolongement' :
        # dans l'ordre, interne externe
        sommet = noeud.sommet
        interne = noeud.famille_valide.element['interne']
        externe = noeud.famille_valide.element['externe']
        coord_int = dico_resolus[interne]
        coord_ext = dico_resolus[externe]
        noeud.valide = True
        vecteur = coord_int - coord_ext
        coord = coord_int + vecteur
        dico_resolus[sommet] = coord

    print_debug('calcul_coord', [f'on a pu calculer les coordonnées {coord} de {sommet}. On les a ajouté au dico'] )

def main_1(input_propre) :
    dico_sommet = construire_arbre(input_propre)
    print_debug('main_1', ['🪷']*10 )
    racine = dico_sommet['X']
    dico_resolus = {} #on a les sommets, coord
    pile = [racine]
    compteur = 0 

    while not len(pile) == 0 and compteur < 10000:
        liste_sommets = [n.sommet for n in pile]
        #print_debug('main_1', [f' 🌹 voici la tête de la pile', liste_sommets])
        print_debug('main_1', [f' 🌹 voici la longueur de la pile', len(liste_sommets)])

        noeud = pile.pop()
        print_debug('main_1' ,[f'on essaie le noeud {noeud.sommet}'])
        if check_valide(noeud, pile):
            calcul_coord(noeud, dico_resolus)
            print(f'check valide au tour {compteur}')
            print(f'on a pu pop {noeud.sommet}')
            print(len(pile))
        else :
            pile = [noeud]+pile # C'est dégeulasse mais sinon ça bloque
            print_debug('main_1' ,[f'on n\'a pas pu calculer de coord ce tour ci, on augmente juste la taille de la pile'])
        compteur+=1
        main_1.pile= pile
    main_1.dico_resolus = dico_resolus
    
def transfo_matrice(pile, dico_resolus) :
    matrice = [[0 for i in range(2*len(pile))] for j in range(2*len(pile ))]
    print(len(matrice))
    matrice_b = [0 for i in range(2*len(pile)) ]
    dico_position = {}
    for i, e in enumerate(pile) :
        dico_position[e.sommet] = i
    for i in range(len(pile)):
        noeud = pile[i]
        if len(noeud.familles) == 0 :
            break
        # on prend juste la première famille
        famille = noeud.familles[0]
        element = famille.element

        if element['commande'] == 'between' :

            ind_x_i = 2*i
            ind_y_i = 2*i+1

            if not famille.enfants[0].valide: # soit c des inconnues
                sommet_1 = element['sommet_1']
                i_1 = dico_position[sommet_1]
                ind_x_s1 = 2*i_1
                ind_y_s1 = 2*i_1+1
                matrice[ind_x_i][ind_x_s1] = 0.5
                matrice[ind_y_i][ind_y_s1] = 0.5
            else :
                sommet_1 = element['sommet_1'] # soit pas 
                coord_x_1, coord_y_1 = dico_resolus[sommet_1]
                matrice_b[ind_x_i] += coord_x_1 / 2
                matrice_b[ind_y_i] += coord_y_1 / 2
            
            if not famille.enfants[1].valide: # soit c des inconnues
                sommet_2 = element['sommet_2']
                i_2 = dico_position[sommet_2]
                ind_x_s2 = 2*i_2
                ind_y_s2 = 2*i_2+1
                matrice[ind_x_i][ind_x_s2] = 0.5
                matrice[ind_y_i][ind_y_s2] = 0.5
            else :
                sommet_2 = element['sommet_2'] # soit pas 
                coord_x_2, coord_y_2 = dico_resolus[sommet_2]
                matrice_b[ind_x_i] += coord_x_2 / 2
                matrice_b[ind_y_i] += coord_y_2 / 2
        

        elif element['commande'] == '+-' :

            ind_x_i = 2*i
            ind_y_i = 2*i+1  

            if not famille.enfants[0].valide: # soit c des inconnues
                source = element['source']
                i_s = dico_position[source]
                ind_x_s = 2*i_s
                ind_y_s = 2*i_s + 1
                matrice[ind_x_i][ind_x_s] =1
                matrice[ind_y_i][ind_y_s] =1
                dep = element['deplacement']
                matrice_b[ind_x_i] += dep[0]
                matrice_b[ind_y_i] += dep[1]
            else :
                source = element['source'] # soit pas 
                coord_x_1, coord_y_1 = dico_resolus[source]
                matrice_b[ind_x_i] += coord_x_1 
                matrice_b[ind_y_i] += coord_y_1 
                dep = element['deplacement']
                matrice_b[ind_x_i] += dep[0]
                matrice_b[ind_y_i] += dep[1]
 

        elif element['commande'] == 'prolongement':

            ind_x_i = 2*i
            ind_y_i = 2*i+1  

            if not famille.enfants[0].valide: # soit c des inconnues
                interne = element['interne']
                i_i = dico_position[interne]
                i_i_x, i_i_y = 2*i_i, 2*i_i+1
                matrice[ind_x_i][i_i_x] = 2
                matrice[ind_y_i][i_i_y] = 2

            else :
                interne = element['interne'] # soit pas 
                coord_x_1, coord_y_1 = dico_resolus[interne]
                matrice_b[ind_x_i] += 2*coord_x_1 
                matrice_b[ind_y_i] += 2*coord_y_1 

            if not famille.enfants[1].valide: # soit c des inconnues
                externe = element['externe']
                i_e = dico_position[externe]
                i_e_x, i_e_y = 2*i_e , 2*i_e +1     
                matrice[ind_x_i][i_e_x] = -1
                matrice[ind_y_i][i_e_y] = -1

            else :
                externe = element['externe'] # soit pas 
                coord_x_1, coord_y_1 = dico_resolus[externe]
                matrice_b[ind_x_i] += -coord_x_1 
                matrice_b[ind_y_i] +=  -coord_y_1 




    return(matrice, matrice_b)          

                        




