# Escreva um programa que leia números até o usuário digitar 0 e imprima quantos números foram
# digitados, o total e a média.
soma = 0
contador = 0

while True:
    numero = int(input("Digite um número (0 para sair): "))
    
    if numero == 0:
        break
        
    soma += numero
    contador += 1

print(f"Você digitou {contador} números.")
print(f"O total é de {soma}.")

if contador > 0:
    print(f"A média deles é de {soma / contador}.")
else:
    print("Nenhum número válido foi digitado para calcular a média.")