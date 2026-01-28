try:
    a = int(input("Premier nombre : "))
    b = int(input("Deuxième nombre : "))
    resultat = a / b
    print("Résultat :", resultat)

except ZeroDivisionError:
    print("Erreur : division par zéro")

except ValueError:
    print("Erreur : tu dois entrer un nombre")

finally:
    print("Programme terminé")