# Escreva um programa que multiplique dois números usando apenas somas, mostrando as parcelas (ex.: 3
# x 4 = 4 + 4 + 4 = 12).
multiplicador = int(input("Digite o primeiro número"))
multiplicando = int(input("Digite o segundo número"))

x = 1
produto = 0

while x <= multiplicador:
    produto = produto + multiplicando
    if x < multiplicador:
        print(f"{multiplicando} + ", end="")
    else:
        print(f"{multiplicando}", end="")
    x += 1

print(f" = {produto}")