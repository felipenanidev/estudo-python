# Escreva um programa que gere uma terceira lista com a união de duas listas, sem repetir elementos.
lista1 = [1,2,3,4,5,6,7]
lista2 =[4,5,6,9,11]

terceira = []

for valor in lista1:
    if valor not in terceira:
        terceira.append(valor)

for valor in lista2:
    if valor not in terceira:
        terceira.append(valor)

print(terceira)