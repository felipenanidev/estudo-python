# Escreva um programa para aprovar financiamento de casa: leia o valor da casa, o salário e em quantos
# anos será pago. A prestação mensal não pode passar de 30% do salário. Mostre se o financiamento foi
# negado ou o valor da prestação.
valorDaCasa = float (input("Digite o valor da casa: "))
salario = float (input("Digite o valor do salário: "))
anosPagamento = int (input("Digite em quantos anos você vai pagar: "))

if anosPagamento == 0:
    print ("Você não pode pagar em 0 mês, não existe essa condição, tente novamente")
else:
    #aqui vamos coverter os anos em mês para operar
    anosMes = anosPagamento * 12

    #calculo da prestação
    prestacao = valorDaCasa / anosMes

    #calculo de 30% do salário
    salarioLimite = salario * 0.30

    if prestacao > salarioLimite:
        print (f"Você não pode comprar o imovel nessas condições, pois o valor da parcela será maior que 30% do seu salário")
    
    else:
        print (f"O valor da prestação será de R${prestacao:5.2f}, pagos em {anosMes} meses")