# Escreva um programa que leia o salário de um funcionário e calcule o aumento: 10% para salários
# acima de R$ 1.250 e 15% para os demais. Imprima o novo salário.
salario = float (input("Digite o salário: "))

if salario > 1250:
    salario_aumento = salario * 1.1
    print (f"O aumento é de 10%, seu salario com aumento é de {salario_aumento:.2f}R$")

else: 
    salario_aumento = salario * 1.15
    print (f"O aumento é de 15%, seu salario com aumento é de {salario_aumento:.2f}R$")