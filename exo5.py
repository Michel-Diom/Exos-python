import math

def calcul_racine(nombre):
    if nombre < 0:
        return "Le nombre doit être positif"
    return math.sqrt(nombre)

print("Le racine carré est :",calcul_racine(16))
print("Le racine carré est :",calcul_racine(-9))
