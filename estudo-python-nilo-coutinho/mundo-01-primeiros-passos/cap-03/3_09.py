# Escreva um programa que leia a quantidade de dias, horas e segundos e calcule o total de segundos.
dias = int(input("Digite a quantidade de dias: "))
horas = int(input("Digite a quantidade de horas: "))
segundos = int(input("Digite a quantidade de segundos: "))

dias_conv = dias*86400
horas_conv = horas*3600

segundos_total = dias_conv + horas_conv + segundos

print(f"O total de segundos é {segundos_total:.0f}s")