def calcul_volume(longueur, largeur, hauteur=6):
    volume = longueur * largeur * hauteur
    return volume

print("Dans ce cas ci on calcule le volume avec la hauteur par défaut et on a comme volume : ",calcul_volume(8,5))
print("Dans ce cas ci on calcule le volume avec la hauteur personalisée et on a comme volume : ",calcul_volume(8,5,4))
