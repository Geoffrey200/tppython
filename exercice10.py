etudiants = []

def ajouter_etudiant(nom, notes):
    etudiants.append({"nom": nom, "notes": notes})

def afficher_statistiques():
    for e in etudiants:
        total = 0
        for note in e["notes"]:
            total = total + note
        moyenne = total / len(e["notes"])
        print(e["nom"], ":", moyenne)

ajouter_etudiant("Jean", [10, 12, 14])
ajouter_etudiant("Marie", [13, 15, 16])

afficher_statistiques()