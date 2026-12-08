#Fixação adicional: Calcule a média de [7,8,9] usando for...of.

soma = 0
notas = [7, 8, 9]

for numero in notas:
    soma += numero

media = soma / len(notas)

print(media)