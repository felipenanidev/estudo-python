#Fixação adicional: Converta "42" para número e 42 para texto. Exiba os tipos.

texto = "42"
numero = 42

texto_convertido = int(texto)
numero_convertido = str(numero)

print (f"""O tipo do texto_convertido é {type(texto_convertido)}, o resultado é {texto_convertido}
       e o do numero_convertido é {type(numero_convertido)} o resultado é {numero_convertido}
       """)