#Escreva uma função que receba dois números e retorne True se o primeiro número for múltiplo do segundo:

def éMultiplo(a, b):
    return a % b == 0

num1 = int(input("Digite o primeiro número: "))
num2 = int(input("Digite o segundo número: "))

resultado = éMultiplo(num1, num2)

if resultado == True:
    print(f"Sim, O número {num1} é multiplo do número {num2}.")
else:
    print(f"Não. O número {num1} não é multiplo de {num2}.")