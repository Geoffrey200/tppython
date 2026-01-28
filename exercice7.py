class Etudiant:
    def __init__(self, nom, matricule, notes):
        self.nom = nom
        self.matricule = matricule
        self.notes = notes

    def moyenne(self):
        total = 0
        for note in self.notes:
            total = total + note
        return total / len(self.notes)

    def afficher(self):
        print("Nom :", self.nom)
        print("Matricule :", self.matricule)
        print("Moyenne :", self.moyenne())


e = Etudiant("Jean", "A001", [10, 12, 14])
e.afficher()
