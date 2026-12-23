identifiant = " p001-2026 "
# 1
print(identifiant)
# 2
identifiant = identifiant.strip()
# 3
identifiant = identifiant.upper()
# 4
identifiant = identifiant.replace("-", "_")
# 5
print(identifiant.startswith("P001"))
# 6
if "2026" in identifiant:
    print("Existe")
else:
    print("N'existe pas")
# 7
print(identifiant)


print("Fin du programme")

rapport = """Patient : AhmedExamen : ECGFrequence cardiaque : 78Resultat : Normal"""
# 1
print(rapport)
# 2
print(len(rapport))
# 3
print(rapport.count("ECG"))
# 4
if "Normal" in rapport:
    print("Existe")
else:
    print("N'existe pas")
# 5
nouveau = rapport.replace("Normal", "À vérifier")
print(nouveau)
# 6
lignes = rapport.splitlines()
print(lignes)

print("Fin du programme")

phrase = input("Donner une phrase : ")
# 1
print(phrase.upper())
# 2
print(phrase.lower())
# 3
print(len(phrase))
# 4
mots = phrase.split()
print(len(mots))
# 5
c = 0
for x in phrase:
    if x in "aeiouyAEIOUY":
        c = c + 1
print(c)
# 6
for x in mots:
    print(x)
# 7
plus_long = mots[0]

for x in mots:
    if len(x) > len(plus_long):
        plus_long = x
print(plus_long)