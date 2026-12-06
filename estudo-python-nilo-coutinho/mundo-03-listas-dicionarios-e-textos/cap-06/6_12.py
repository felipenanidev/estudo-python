# Escreva um programa que encontre o menor valor de uma lista.
L = [99, 1, 7, 2, 4]

mínimo = L[0]

for e in L:
    if e < mínimo:
        mínimo = e
print(mínimo)