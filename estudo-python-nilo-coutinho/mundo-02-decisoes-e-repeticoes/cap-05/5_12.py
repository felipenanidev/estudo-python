# Altere o programa anterior para ler também o período do investimento e, a cada mês, pedir um novo
# depósito que será somado ao saldo.
deposito = float(input("Digite o valor do depósito: "))
taxaJuros = float(input("Qual a taxa de juros da poupança em %? ")) / 100
periodo = int(input("Digite o período do investimento: "))
contador = 1
valorComJuros = deposito

while contador <= periodo:
    ganhoMesJuros = valorComJuros * taxaJuros
    valorComJuros = valorComJuros + ganhoMesJuros
    novoDeposito = float(input("Qual o valor do novo depósito? em R$: "))
    print(f"O valor ganho em juros esse mês é de R${ganhoMesJuros:.2f}")
    print(f"O total acumulado é de R${valorComJuros:.2f}")
    valorComJuros = valorComJuros + novoDeposito
    contador += 1

print(f"O valor total com os juros é de R${valorComJuros:.2f}")