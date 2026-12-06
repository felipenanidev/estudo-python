# Escreva um programa que leia três números e imprima qual deles é o maior.
numero_1 = float (input("Digite o primeiro numero: "))
numero_2 = float (input("Digite o segundo numero: "))
numero_3 = float (input("Digite o terceiro numero: "))

if numero_1 > numero_2 and numero_3:
    print (f"O primeiro numero digitado, {numero_1:.2f} , é o maior de todos")
    
elif  numero_2 > numero_3:
    print (f"O segundo numero digitado, {numero_2:.2f} , é o maior de todos")
    
else:
    print (f"O terceiro numero digitado, {numero_3:.2f} , é o maior de todos")