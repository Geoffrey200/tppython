liste = [5, 2, 9, 1]

for i in range(len(liste)):
    for j in range(len(liste) - 1):
        if liste[j] > liste[j + 1]:
            temp = liste[j]
            liste[j] = liste[j + 1]
            liste[j + 1] = temp

print("Liste triée :", liste)

recherche = 9
trouve = False

for i in range(len(liste)):
    if liste[i] == recherche:
        trouve = True
        print("Valeur trouvée à la position", i)

if trouve == False:
    print("Valeur non trouvée")