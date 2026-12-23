T=[36.8, 37.1, 37.5, 38.2, 37.9, 37.4]
#1
print (T)
#2
print(T[0])
print(T[-1])
#3
print(T[2])
#4
T.append(37.2)
print(T)
#5
T[1]=37.0
print(T)
#6
T.remove(38.2)
print(T)
#7
nbr=len(T)
print("nbr=",nbr)
#8
my = sum(T) / len(T)
print("Moyenne=",my)
#9
print("Température maximale :", max(T), "°C")
print("Température minimale :", min(T), "°C")
#10
z = []
for i in range(0, len(T)):
    if T[i] > 37.5:
        z.append(T[i])
print(z)
