
def ft_has_duplicate(liste):
    liste_vide =[]
    for nombre in liste:
        if nombre in liste_vide:
            return True
        else:
            liste_vide.append(nombre)
    return False


liste = [10,20,1,2,3,4,5,6,7,100]
print(ft_has_duplicate(liste))