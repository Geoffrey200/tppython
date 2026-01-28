fichier = open("notes.txt", "w")
fichier.write("10\n")
fichier.write("12\n")
fichier.write("14\n")
fichier.close()

fichier = open("notes.txt", "r")
lignes = fichier.readlines()
fichier.close()

total = 0
for ligne in lignes:
    total = total + int(ligne)

moyenne = total / len(lignes)

fichier = open("resultat.txt", "w")
fichier.write("Moyenne : ")
fichier.write(str(moyenne))
fichier.close()