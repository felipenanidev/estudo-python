# Escreva um programa que leia o preço de uma mercadoria e o percentual de desconto e imprima o preço
# original e o preço com o desconto aplicado.
preco_mercadoria = float (input ("Digite o valor da mercadoria: "))
valor_desconto = float (input("Digite o percentual de desconto: "))

valor_desconto_porcentagem = valor_desconto/100

calculo_desconto = preco_mercadoria * valor_desconto_porcentagem

preco_com_desconto = preco_mercadoria - calculo_desconto


print(f"O valor anterior era R${preco_mercadoria:5.2f}, agora com um desconto de {valor_desconto:2.0f}% fica R${preco_com_desconto:5.2f}")