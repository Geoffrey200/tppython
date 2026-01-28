etudiants = []

etudiant1 = {"nom": "Jean", "age": 20, "moyenne": 12}
etudiant2 = {"nom": "Paul", "age": 19, "moyenne": 8}

etudiants.append(etudiant1)
etudiants.append(etudiant2)

print("Étudiants admis :")

for e in etudiants:
    if e["moyenne"] >= 10:
        print(e["nom"])

somme = 0
for e in etudiants:
    somme = somme + e["moyenne"]

moyenne_classe = somme / len(etudiants)
print("Moyenne de la classe :", moyenne_classe)