#Fixação adicional: Calcule desconto de 15% em uma compra de R$ 80.

valorCompra = 80

valorDesconto = 0.15

desconto = valorCompra * valorDesconto

compraComDesconto = valorCompra - desconto

print (f"""
       Você teve R${desconto:5.2f} de desconto
       Sua compra de R${valorCompra:5.2f} vai sair por R${compraComDesconto:5.2f}
       
       """)

