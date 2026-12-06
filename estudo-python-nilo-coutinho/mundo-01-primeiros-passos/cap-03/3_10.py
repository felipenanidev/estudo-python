# Escreva um programa que leia o salário e a porcentagem de aumento e imprima o salário anterior e o
# novo salário com o aumento.
salario = float (input ("Digite o valor do salario: "))
aumento = float (input("Digite a porcentagem do aumento: "))

aumento_porcentagem = aumento/100

calculo_aumento = salario * aumento_porcentagem

salario_novo = salario + calculo_aumento

print(f"Seu salário anterior era R${salario:5.2f}, agora com o aumento de {aumento:2.0f}% fica R${salario_novo:5.2f}")