#Fixação adicional: Calcule tarifa: até 10 km inclusive R$ 8, acima R$ 12; rejeite distância negativa.

distancia = float(input("Digite a distância percorrida: "))

if distancia <=0 :
    print("Distância inválida, digite um valor maior que zero")
elif distancia <=10:
    print("A tarifa é de R$ 8.00")
else:
    print("A tarifa é de R$ 12.00")