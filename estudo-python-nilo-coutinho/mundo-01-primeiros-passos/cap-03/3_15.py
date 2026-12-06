# Escreva um programa que leia quantos cigarros a pessoa fuma por dia e há quantos anos fuma, e
# calcule quantos dias de vida ela perdeu, sabendo que cada cigarro reduz a vida em 10 minutos.
print ("Vamos calcular o seu desperdicio de vida fumando :)")

cigarros_dia = int(input("Quantos cigarros você pita por dia?: "))
cigarros_ano = int(input("Quantos anos você pita?: "))

#vamos calcular a base de calculo de perda de vida por cigarro 
perda_por_cigarro = 10
# quantidade de cigarros fumados
quantidade_cigarros = cigarros_dia*(cigarros_ano*365)

perda_minutos_por_anos = quantidade_cigarros * perda_por_cigarro

# converter a perda de minutos para dias

conversor_dias = perda_minutos_por_anos / 1440

print(f"Ao longo de todo esse tempo pitando essa quantidade, você perdeu {conversor_dias:.0f} dias de vida")