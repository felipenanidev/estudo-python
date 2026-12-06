# Escreva um programa que leia uma temperatura em graus Celsius e a converta para graus Fahrenheit (F
# = 9C/5 + 32).
graus_celcius = float (input("Digite a temperatura em graus celcius"))

graus_fahrenheit = ((9*graus_celcius) / 5) + 32

print (f"A sua temperatura convertida de graus Celcius para Fahrenheit é de {graus_fahrenheit:5.2f}°F")