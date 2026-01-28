nom = input("Donne ton nom : ")
age = int(input("Donne ton âge : "))

if age >= 18:
    print("Tu es majeur")
else:
    print("Tu es mineur")

print("Nombres pairs entre 1 et 100 :")

for i in range(1, 101):
    if i % 2 == 0:
        print(i)