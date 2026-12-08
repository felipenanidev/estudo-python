#Fixação adicional: Gere uma matriz de multiplicação 3 por 3 usando laços aninhados.

matriz = []

for linha in range(1, 4):
    linha_atual = []
    for coluna in range(1, 4):
        linha_atual.append(linha * coluna)
    matriz.append(linha_atual)

for linha in matriz:
    print(linha)