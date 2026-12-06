# Exercício extra: escreva uma função recursiva que faça uma contagem regressiva a partir de um número
# e, no final, imprima "Valendo !".
def contagem_regressiva (numero):
    if numero >= 1:
        print (numero)
        numero = numero - 1
        contagem_regressiva (numero)
        
    else:
        print ("Valendo !")

numero_escolhido = int(input("Digite o numero escolhido"))

contagem_regressiva (numero_escolhido)