#Faixas: teste 29.99, 30, 49.99 e 50. Descontos esperados: 0%, 5%, 5%, 10%.

valores = [29.99, 30, 49.99, 50]

for valor in valores:
    if valor >= 50:
        taxa_desconto = 0.10
    elif valor >= 30:
        taxa_desconto = 0.05
    else:
        taxa_desconto = 0

    percentual = int(taxa_desconto * 100)
    valorTotal = valor - (valor * taxa_desconto)
    print(f"""
          Valor: R$ {valor:5.2f} -> Desconto: {percentual}%
          Valor Total : R$ {valorTotal:5.2f}
          """)