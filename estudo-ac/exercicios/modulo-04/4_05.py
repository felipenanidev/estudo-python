#Desafio: verifique simultaneamente quantidade > 0, quantidade <= estoque e valorPago >= total.

quantidade = int(input("Digite a quantidade: "))
estoque = int(input("Digite o quanto há no estoque: "))
preco_unitario = float(input("Digite o preço unitário: "))
valor_pago = float(input("Digite o valor pago: "))

total = quantidade * preco_unitario

print(quantidade > 0 and quantidade <= estoque and valor_pago >= total)