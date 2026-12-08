#Estoque: valide pedidos de quantidades 0, 1, 5 e 6 para estoque igual a 5. Discuta por que 0 exige uma regra adicional.

estoque = 5

pedido_1 = 0
pedido_2 = 1
pedido_3 = 5
pedido_4 = 6

print(pedido_1 > 0 and pedido_1 <= estoque)  # Saída: False (barrado pela regra > 0)
print(pedido_2 > 0 and pedido_2 <= estoque)  
print(pedido_3 > 0 and pedido_3 <= estoque)  
print(pedido_4 > 0 and pedido_4 <= estoque)  