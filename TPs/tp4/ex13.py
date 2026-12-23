E = ["ECG", "IRM", "Scanner", "Échographe", "Moniteur multiparamétrique"]
print(E)
E.append("Défibrillateur")
print(E)
E.remove("Scanner")
print(E)
if "ECG" in E:
    print("ECG existe")
else:
    print("ECG n'existe pas")
z = []
for i in range(0, len(E)):
    if len(E[i]) > 8:
        z.append(E[i])
print(z)
n = len(E)
print("nbr =", n)
C = E.copy()
print("Liste E :", E)
print("Liste C :", C)

