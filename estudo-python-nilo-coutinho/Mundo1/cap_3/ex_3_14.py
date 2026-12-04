print("Vamos calcular o quanto que você deverá pagar :)")

distancia_percorrida = float (input("Digite a distancia percorrida: "))
dias_alugados = int (input("Quantos dias o carro ficou alugado?: "))

valor_dia = dias_alugados * 60
valor_distancia = distancia_percorrida * 0.15

valor_total = valor_dia + valor_distancia

print (f"O total a ser pago pelo aluguel do carro é {valor_total:5.2f}R$")