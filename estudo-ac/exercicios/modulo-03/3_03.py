#Negação: crie pedidoBloqueado a partir de !podeComprar.

#Cliente pode comprar
pode_comprar = True
pedido_bloqueado = not pode_comprar
print(pedido_bloqueado)

#Cliente não pode comprar
pode_comprar = False
pedido_bloqueado = not pode_comprar
print(pedido_bloqueado)