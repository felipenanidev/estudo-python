# Escreva um programa que leia uma medida em metros e imprima essa medida convertida para milímetros.
medida = float(input("Digite o valor em metros da medida: "))

conversao = medida * 1000

print(f"A medida em milimetros é:{conversao:5.0f}mm")