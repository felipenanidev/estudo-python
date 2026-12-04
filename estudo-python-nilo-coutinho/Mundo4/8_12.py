def Comparativo (string,lista):
    if string in lista:
        return True
    else:
        return False
        
print(Comparativo("feijão", ["maçã", "banana"]))