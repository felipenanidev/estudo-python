#Disponibilidade: exiba "Em estoque", "Estoque baixo" ou "Esgotado" para quantidades > 5, entre 1 e 5, e 0, respectivamente.

quantidades = [1, 5, 0]

for item in quantidades:
    if item > 5:
        print ("Em estoque")
    elif 1 <= item <= 5:
        print ("Estoque baixo")
    else:
        print("Esgotado")
        
        
