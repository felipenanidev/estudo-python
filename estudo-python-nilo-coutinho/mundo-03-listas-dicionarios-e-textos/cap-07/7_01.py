#Escreva um programa que leia duas strings. Verifique se a segunda ocorre dentro da primeiro e imprima a posição de ínicio

primeira = "AABBEFAAT"
segunda = "BE"

posicao = primeira.find(segunda)

if posicao != -1: print(f"'{segunda}' encontrado na posição {posicao} de {primeira}") 

else: print(f"'{segunda}' não foi encontrado")