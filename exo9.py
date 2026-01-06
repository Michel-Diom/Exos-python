def somme_serie(debut, fin, pas=1):
    serie = range(debut, fin, pas)
    resultat = sum(serie)
    return resultat

print("La somme de la série est :" ,somme_serie(1, 25, 5))