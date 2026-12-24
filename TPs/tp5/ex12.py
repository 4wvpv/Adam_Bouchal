F = [72, 75, 80, 78, 85, 90, 76, 82]
#1
print(F)
#2
#Ajouter une nouvelle mesure (par exemple 88) :
F.append(88)
print(F)
#3
F.sort()
print("Ordre croissant :", F)
#4
F.sort(reverse=True)
print("Ordre décroissant :", F)
#5
n = F.count(80)
print("nbr =", n)
#6
if 90 in F:
    print("90 existe")
else:
    print("90 n'existe pas")
#7
z = []
for i in range(0, len(F)):
    if F[i] > 80:
        z.append(F[i])
print(z)
#8
m = sum(F) / len(F)
print("Moyenne =", round(m, 2))