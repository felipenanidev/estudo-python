# Escreva um programa que procure dois valores digitados em uma lista e informe a posição de cada um,
# ou que não foi encontrado.
L = [15, 7, 27, 39]

p = int(input("Digite o primeiro valor a procurar: "))
v = int(input("Digite o segundo valor a procurar: "))

x = 0
achou_primeiro = False
achou_segundo = False

while x < len(L):
    if L[x] == p:
        print(f"{p} (primeiro valor) foi achado na posição {x}")
        achou_primeiro = True
    if L[x] == v:
        print(f"{v} (segundo valor) foi achado na posição {x}")
        achou_segundo = True
    x += 1

if achou_primeiro == False:
    print(f"{p} não foi encontrado")
if achou_segundo == False:
    print(f"{v} não foi encontrado")