#Desafio: registre valor inicial do caixa, some duas vendas e desconte uma despesa; imprima saldo inicial e final.

valor_caixa = 54.34

valor_venda = 6.12

quantidade = 2

despesa = 13.81

valor_final = ((valor_caixa +(valor_venda*quantidade)) - despesa)

print (f"""
       Você vendeu R${valor_venda*quantidade:5.2f}
       E teve uma despesa de R${despesa}
       O seu valor inicial era de R${valor_caixa}
       O valor final após as vendas e a despesa é de R${valor_final:5.2f}
       """
       )