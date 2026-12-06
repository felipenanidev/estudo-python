#Fixação adicional: Calcule a média de 7, 8 e 9.

notas = [7, 8, 9]
total = 0

for n in notas:
    total = total + n

media = total / len(notas)
print(f"A média das notas {notas} foi de {media}")