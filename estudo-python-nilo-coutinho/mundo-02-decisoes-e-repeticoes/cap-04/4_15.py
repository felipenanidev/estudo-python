# Escreva um programa que leia a hora atual e mostre a saudação: bom dia (antes das 12h), boa tarde
# (até as 18h) ou boa noite.
hora = int(input("Digite a hora atual: "))
if hora < 12:
    print("Bom dia vagabundo!")
elif hora < 18:
    print("Boa tarde meu consagrado")
else:
    print("Boa noite morcego")
    