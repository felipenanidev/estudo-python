#Escreva um programa que leia uma string e imprima quantas vezes cada caractere aparece nessa string.

s = "TTAAC"
vistas = []

for letra in s:
    if letra not in vistas:
        quantidade = s.count(letra)
        print(f"{letra}: {quantidade}x")
        vistas.append(letra)
        
resultado = "".join(vistas)
print(vistas)