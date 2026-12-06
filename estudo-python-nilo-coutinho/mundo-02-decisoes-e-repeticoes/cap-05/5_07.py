# Escreva um programa que leia um número e o começo e o fim da tabuada, e imprima a tabuada desse
# número nesse intervalo.
n = int(input("Tabuada de: "))
comeco = int(input("Digite o começo da tabuada: "))
fim = int(input("Digite o fim da tabuada: "))
x = comeco
while x <= fim:
    print(f"{n} x {x} = {n * x}")
    x += 1