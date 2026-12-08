#While: simule consumo de um estoque inicial igual a 5, retirando uma unidade por iteração até chegar a zero.

estoque = 5

while estoque > 0:
    print(f"Ainda há {estoque} itens no estoque")
    estoque -= 1

print("Acabou o estoque")