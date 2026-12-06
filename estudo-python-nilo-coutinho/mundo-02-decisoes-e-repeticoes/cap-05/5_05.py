# Escreva um programa que imprima os 10 primeiros múltiplos de 3.
x = 1
contador = 0

while contador < 10:
    if x % 3 == 0:
        print(x)
        contador += 1
    x += 1

