# Escreva um programa que leia um número a e diga se ele é menor que 10, está entre 10 e 20 ou é maior
# que 20.
valor_a = int(input("Digite o valor de a: "))

if valor_a < 10:
    print("a é menor que 10")
elif valor_a >= 10 and valor_a < 20:
    print ("a é maior que 10 e menor que 20")
else:
    print ("a é maior que 20")