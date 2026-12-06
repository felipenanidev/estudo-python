"""Desafio: receba valores fixos "9.90" e "2", converta-os, calcule o total e apresente os dados e tipos resultantes."""

valor_1 = "9.90"
valor_2 = "2"

valor_1_convertido = float(valor_1)
valor_2_convertido = float(valor_2)

total = valor_1_convertido + valor_2_convertido

print (f"""O total é {total}
       Os tipos são:
       {type(valor_1)}
       {type(valor_2)}
       {type(valor_1_convertido)}
       {type(valor_2_convertido)}
       {type(total)}""")