import time

def compteur(seconds):
    while seconds > 0 :
        print("Temps restant :", seconds)
        time.sleep(1)
        seconds -= 1
    print("Temps écoulé !")

compteur(10)
