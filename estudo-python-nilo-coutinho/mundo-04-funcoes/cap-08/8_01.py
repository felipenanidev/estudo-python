#Escreva uma função que retorne o maior de dois números:

def maiorNumero(a, b):
    if a > b:
        return a
    else:
        return b

num1 = int(input("Digite o primeiro número: "))
num2 = int(input("Digite o segundo número: "))

resultado = maiorNumero(num1, num2)

print(f"O maior número digitado é {resultado}.")