# Escreva uma função que receba uma string e uma lista e retorne True se a string estiver na lista, ou
# False se não estiver.
def Comparativo (string,lista):
    if string in lista:
        return True
    else:
        return False
        
print(Comparativo("feijão", ["maçã", "banana"]))