# Escreva um programa que leia um número e imprima a tabuada dele, de 1 a 10.
n = int(input("Tabuada de: "))
x = 1
while x <= 10:
    print(f"{n} x {x} = {n * x}")
    x += 1