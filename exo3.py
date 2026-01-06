def analyser_liste(nombres):
    somme = sum(nombres)
    moyenne = somme / len(nombres)
    maximum = max(nombres)

    print("Somme :", somme)
    print("Moyenne :", moyenne)
    print("Maximum :", maximum)


entree = input("Entrez des nombres séparés par des espaces : ")
mots = entree.split()

nombres = []
for valeur in mots:
    nombres.append(int(valeur))

analyser_liste(nombres)
