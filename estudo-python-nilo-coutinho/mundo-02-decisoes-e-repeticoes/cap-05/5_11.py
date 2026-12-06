# Escreva um programa que leia um depósito e a taxa de juros mensal da poupança e, durante 24 meses,
# imprima o ganho em juros do mês e o total acumulado.
deposito = float (input("Digite o valor do depósito: "))
taxaJuros = float(input("Qual a taxa de juros da poupança em %? ")) / 100
periodo = 24
contador = 1
valorComJuros = deposito
ganhoMesJuros = 0


while contador <= periodo:
    valorComJuros = valorComJuros + (valorComJuros * taxaJuros)
    ganhoMesJuros = valorComJuros - deposito
    print (f"O valor ganho em juros esse mês é de R${ganhoMesJuros:5.2f}")
    print (f"O total acumulado é de R${valorComJuros:5.2f}")
    contador += 1
print (f"O valor total com os juros é de R${valorComJuros:5.2f}")