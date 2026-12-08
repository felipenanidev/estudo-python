#Filtro manual: conte quantos pedidos de [12, 35, 8, 50, 30] são >= 30. Esperado: 3.

pedidos = [12, 35, 8, 50, 30]
contagem = 0

for pedido in pedidos:
    if pedido >= 30:
        contagem += 1
        
print(contagem)