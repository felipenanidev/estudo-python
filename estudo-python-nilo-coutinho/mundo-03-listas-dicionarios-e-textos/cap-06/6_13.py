# Dada uma lista de temperaturas, escreva um programa que imprima a temperatura máxima, a mínima e a
# média.
L = [-10, -8, 0, 1, 2, 5, -2, -4]

mínimo = L[0]
máximo = L[0]
total = 0

for e in L:
    if e < mínimo:
        mínimo = e
    elif e > máximo:
        máximo = e
    total += e

média = total / len(L)

print(f"Temperatura máxima: {máximo:5.2f}")
print(f"Temperatura mínima: {mínimo:5.2f}")
print(f"Temperatura média:  {média:5.2f}")