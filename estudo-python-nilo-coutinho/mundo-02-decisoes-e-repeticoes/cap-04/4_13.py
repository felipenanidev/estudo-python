# Escreva um programa que leia dois números inteiros a e b e diga qual é maior, usando o operador not
# na condição.
a = int(input("Digite o valor de a: "))
b = int(input("Digite o valor de b: "))

if not a > b:
    print("b é maior que a")
else:
    print("a é maior que b")