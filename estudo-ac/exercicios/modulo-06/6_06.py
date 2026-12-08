# Desafio: encontre o maior e o menor valor de um array sem usar Math.max, Math.min ou sort; trate o array vazio.

import random

lista = []

# Gera 10 números aleatórios entre 1 e 100
for _ in range(0, 10):
    lista.append(random.randint(1, 100))

print(f"Lista gerada: {lista}")

# 1. Trata a lista vazia antes de tentar ler qualquer posição
if not lista:
    print("A lista está vazia. Não há maior nem menor valor.")
else:
    # 2. Inicializa com o primeiro item real da lista, nunca com 0
    menor = lista[0]
    maior = lista[0]

    # 3. Percorre todos os itens com 'for'
    for numero in lista:
        if numero < menor:
            menor = numero
        if numero > maior:
            maior = numero

    print(f"Menor valor: {menor}")
    print(f"Maior valor: {maior}")