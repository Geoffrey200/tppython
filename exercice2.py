def calcul_moyenne(notes):
    total = 0
    nombre = 0

    for note in notes:
        total = total + note
        nombre = nombre + 1

    moyenne = total / nombre
    return moyenne


def mention(moy):
    if moy < 10:
        return "Ajourné"
    elif moy >= 10 and moy < 12:
        return "Passable"
    elif moy >= 12 and moy < 14:
        return "Bien"
    else:
        return "Très bien"


liste_notes = [10, 12, 14]
moyenne = calcul_moyenne(liste_notes)

print("Moyenne :", moyenne)
print("Mention :", mention(moyenne))