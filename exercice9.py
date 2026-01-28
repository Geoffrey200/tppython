import csv

fichier = open("employes.csv", "r")
lecteur = csv.DictReader(fichier)

total = 0
nombre = 0

for ligne in lecteur:
    total = total + float(ligne["salaire"])
    nombre = nombre + 1

fichier.close()

moyenne = total / nombre

rapport = open("rapport.txt", "w")
rapport.write("Salaire moyen : ")
rapport.write(str(moyenne))
rapport.close()