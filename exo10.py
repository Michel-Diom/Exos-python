import time
def chronometrer_operation():
    debut = time.time()

    somme = 0
    for i in range(1,1000000):
        somme = somme + i

    fin = time.time()
    print("Temps écoulé est :", fin - debut, "secondes")

chronometrer_operation()