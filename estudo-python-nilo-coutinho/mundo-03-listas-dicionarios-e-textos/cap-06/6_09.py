# Escreva um programa que procure dois valores digitados em uma lista e informe qual dos dois foi
# achado primeiro, e em que posição.
L = [15, 7, 27, 39]

p = int(input("Digite o primeiro valor a procurar: "))
v = int(input("Digite o segundo valor a procurar: "))

x = 0
while x < len(L):
    if L[x] == p:
        print(f"{p} (primeiro valor) foi achado primeiro, na posição {x}")
        break
    elif L[x] == v:
        print(f"{v} (segundo valor) foi achado primeiro, na posição {x}")
        break
    x += 1
else:
    print(f"{p} e {v} não foram encontrados")