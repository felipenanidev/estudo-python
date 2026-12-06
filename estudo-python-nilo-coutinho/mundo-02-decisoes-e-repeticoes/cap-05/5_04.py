# Escreva um programa que leia um número e imprima todos os números ímpares de 1 até esse número.
fim = int(input("Digite o ultimo número a imprimir: "))

x = 1
while x <= fim:
    if x % 2 != 0:
        print(x)
    x = x + 1