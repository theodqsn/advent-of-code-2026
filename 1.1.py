from collections import Counter

def lire_fichier(path) :
    with open(path) as f : 
        liste = f.read().splitlines()

def compter_occurences(liste): 
    nouvelle_liste =[] # en 0 on met le nombre d'occurences, en 1 la valeur
    liste_des_elements =[] # on liste les éléments différents. Mêmes indices que pour nouvelle_liste
    for element in liste: 
        Flag = True
        for indice, comp in enumerate(liste_des_elements) : 
            if comp == element :
                Flag = False
                nouvelle_liste[indice][0]+=1
                break
        if Flag : 
            liste_des_elements.append(element)
            nouvelle_liste.append([1, element])

    return(nouvelle_liste)

def clean_liste(liste_originelle):
    liste_occurences = compter_occurences(liste_originelle)
    clean_liste.liste_occurences = liste_occurences
    clean_liste.liste_triee = sorted(liste_occurences, key=lambda x: x[0], reverse=True)
    return(clean_liste.liste_triee)
    
# Je change des trucs

