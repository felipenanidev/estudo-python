#Fixação adicional: Troque os valores de duas variáveis a=10 e b=20 usando uma auxiliar.

a = 10
b = 20

print (f"""
       O valor de a agora é {a}
       e o valor de b agora é {b}""")

bAux = a
aAux = b

a = aAux
b = bAux

print (f"""
       O novo valor de a agora é {a}
       e o novo valor de b agora é {b}""")