temperaturas = [[28, 31, 34, 33], [25, 27, 29, 28], [32, 35, 36, 34], [24, 26, 25, 27]]
soma = 0
medias = []
cont33 = 0
contadores = []

for i in range(len(temperaturas)):
    for j in range(4):
        if temperaturas[i][j] >= 33:
            cont33 += 1
        soma += temperaturas[i][j]
    medias.append(soma/4)
    contadores.append(cont33)
    cont33 = 0
    soma = 0

for i in range(4):
    print(f"\nSALA {i+1}")
    print(f"MÉDIA DE TEMPERTURA: {medias[i]}°C")
    print(f"QUANTIDADE DE REGISTROS 33°C+: {contadores[i]}")

for i in range(4):
    if max(contadores) == contadores[i]:
        print(f"\nSALA COM MAIOR RISCO: SALA {i+1}")
