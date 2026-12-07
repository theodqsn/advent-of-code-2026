import numpy as np

def debug(liste_noms):
    for nom in liste_noms:
        setattr(debug, nom, True)

def print_debug(nom , liste_a_print):
    if getattr(debug, nom, False) :
        for e in liste_a_print:
            print(e)

def extraire_input(path_input):
    propre = []

    with open(path_input, 'r') as f :
        brut = f.read().splitlines()
    
    for ligne in brut :
        pre, post = ligne.split(' is ')

        # cas at
        if post[0]== 'a':
            coord_x_str, coord_y_str = (post[3:]).split(',')
            coord = np.array([float(coord_x_str), float(coord_y_str)])
            element = {'sommet' : pre, 'commande' : 'at', 'coordonnees' : coord }
            propre.append(element)

        # cas between
        if post[0] == 'b':
            _,sommet_1, _, sommet_2 = post.split(' ')
            element = {'sommet' : pre, 'commande': 'between', 'sommet_1' : sommet_1, 'sommet_2': sommet_2}
            propre.append(element)

        # cas +-
        if post[0] == '+' or post[0] == '-':
            coord_str, _,  sommet = post.split(' ')
            coord_x_str, coord_y_str = coord_str.split(',')
            coord  = np.array([float(coord_x_str), float(coord_y_str)]) 
            element = { 'sommet' : pre, 'commande': '+-', 'deplacement': coord, 'source': sommet }
            propre.append(element)

            # Et aussi l'autre sens
            element_inverse = { 'sommet' : sommet, 'commande': '+-', 'deplacement': -coord, 'source': pre }
            propre.append(element_inverse)

    return(propre)

class Noeud :
    def __init__(self, element):
        self.sommet = element['sommet']
        self.element = element
        self.valide = False
        self.commande = element['commande']

    def init_enfants(self,dico_sommets):
        # dico_sommet est de la forme clé : sommet, valeur : Noeud

        if self.commande == 'at' :
            self.enfants = []

        if self.commande == '+-' :
            sommet_a_trouver = self.element['source']
            self.enfants = [dico_sommets[sommet_a_trouver]]

        if self.commande == 'between' :
            sommet_1 = self.element['sommet_1']
            sommet_2 = self.element['sommet_2']
            self.enfants= [dico_sommets[sommet_1], dico_sommets[sommet_2]]

def ajouter_noeud(input_propre, dico_sommets, sommet, pile):

    #on recupère l'élément 
    for e in input_propre :
        if e['sommet'] == sommet :
            element = e
            print_debug('ajouter_noeud', [f'on a récupéré l\'élément correspondant', element])
            break
    print_debug('ajouter_noeud', [f'fin de recherche de l\'element'])
    
    # On commence par ajouter le noeud vide. Possible qu'il y soit déjà: 
    print_debug('ajouter_noeud', [f'on veut ajouter le noeud {sommet}'])
    if sommet in dico_sommets.keys():

        est_deja_dedans = True
        print_debug('ajouter_noeud', [f'il est déjà présent dans notre dico '])

    else :

        est_deja_dedans = False
        dico_sommets[sommet] = Noeud(element)
        print_debug('ajouter_noeud', [f'pas déjà présent dans le dico, on l\'ajoute'] )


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

    print_debug('ajouter_noeud', [f'on ajoute ses enfants {enfants} au dico'])
    for enfant in enfants :
        for e in input_propre :
            if e['sommet'] == enfant :
                element_enfant = e
                print_debug('ajouter_noeud', [f'on a trouvé l\'élément de l\'enfant correspondant', element_enfant, f'pour l\'enfant {enfant}', f'on l\'ajoute au dico si il y est pas déjà'])
                break
        if not enfant in dico_sommets.keys():
            dico_sommets[enfant] = Noeud(element_enfant)
        
    # On relie les enfants au Noeud
    print_debug('ajouter_noeud', [f'Maintenant que ses enfants sont dans le dico on peut les relier au Noeud'])
    (dico_sommets[sommet]).init_enfants(dico_sommets)

    # On ajoute les enfants à la pile (vu que pour l'instant ils sont là mais pas reliés à leurs enfants)
    for enfant in enfants :
        pile.append(enfant)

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
    if noeud.valide or len(noeud.enfants) == 0 :
        return True
    else :
        tous_valides = True
        for enfant in noeud.enfants :
            if not enfant.valide and not in_liste(enfant, pile):
                tous_valides = False
                pile.append(enfant)
        return(tous_valides)
                
def calcul_coord(noeud, dico_resolus) :
    # Prend un noeud valide, va chercher les valeurs de ses enfants et calcule sa valeur
    if noeud.commande == 'at' :
         coord = noeud.element['coordonnees']
         sommet = noeud.element['sommet']
         noeud.valide = True
         dico_resolus[sommet] = coord

    elif noeud.commande == 'between' :
        sommet = noeud.sommet
        sommet_1 = noeud.element['sommet_1']
        sommet_2 = noeud.element['sommet_2']
        coord_1 = dico_resolus[sommet_1]
        coord_2 = dico_resolus[sommet_2]
        coord = (coord_1 + coord_2)/2
        noeud.valide = True
        dico_resolus[sommet] = coord

    elif noeud.commande == '+-':
        sommet = noeud.sommet
        source = noeud.element['source']
        coord_source = dico_resolus[source]
        deplacement = noeud.element['deplacement']
        coord = coord_source + deplacement 
        noeud.valide = True
        dico_resolus[sommet] = coord

    print_debug('calcul_coord', [f'on a pu calculer les coordonnées {coord} de {sommet}. On les a ajouté au dico'] )

def main_1(input_propre) :
    dico_sommet = construire_arbre(input_propre)
    print_debug('main_1', ['🪷']*10 )
    racine = dico_sommet['X']
    dico_resolus = {} #on a les sommets, coord
    pile = [racine]

    while not len(pile) == 0 :
        noeud = pile[-1]
        print_debug('main_1' ,[f'on essaie le noeud {noeud.sommet}'])
        if check_valide(noeud, pile):
            pile.pop()
            calcul_coord(noeud, dico_resolus)
        else :
            print_debug('main_1' ,[f'on n\'a pas pu calculer de coord ce tour ci, on augmente juste la taille de la pile'])

    main_1.dico_resolus = dico_resolus
    
