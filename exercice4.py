phrase = input("Entre une phrase : ")

mots = phrase.split(" ")
print("Nombre de mots :", len(mots))

mot_long = mots[0]

for mot in mots:
    if len(mot) > len(mot_long):
        mot_long = mot

print("Mot le plus long :", mot_long)

phrase_sans_espace = phrase.replace(" ", "")
phrase_min = phrase_sans_espace.lower()

if phrase_min == phrase_min[::-1]:
    print("C'est un palindrome")
else:
    print("Ce n'est pas un palindrome")