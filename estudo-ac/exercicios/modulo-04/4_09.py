# 1. Fixação adicional: Valide nota no intervalo de 0 a 10 para -1, 0, 10, 11.

nota_1 = -1
nota_2 = 0
nota_3 = 10
nota_4 = 11

print(0 <= nota_1 <= 10) # False
print(0 <= nota_2 <= 10) # True
print(0 <= nota_3 <= 10) # True
print(0 <= nota_4 <= 10) # False