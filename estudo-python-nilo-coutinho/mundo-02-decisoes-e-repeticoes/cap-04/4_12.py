# Escreva um programa que leia o consumo em kWh e o tipo de instalação (R residencial, I industrial, C
# comercial) e calcule o valor da conta: R até 500 kWh R$ 0,40 e acima R$ 0,65; I até 1000 kWh R$ 0,60
# e acima R$ 0,55; C até 5000 kWh R$ 0,60 e acima R$ 0,55.
quantidadeKWh = float (input("Digite a quantidade de KW/h: "))
print ("Digite qual o tipo de instalação")
tipoInstalacao = input ("(R) para residências , (I) para indústrias e (C) para comércios: ").upper()

if tipoInstalacao == "R":
    if quantidadeKWh > 500:
        
        valorPagar = quantidadeKWh * 0.65
    else:
        valorPagar = quantidadeKWh * 0.40
    print (f"O valor a ser pago será R${valorPagar:.2f}")
    
elif tipoInstalacao =="I":
    if quantidadeKWh > 1000:
        
        valorPagar = quantidadeKWh * 0.55
    else:
        valorPagar = quantidadeKWh * 0.60
    print (f"O valor a ser pago será R${valorPagar:.2f}")
elif tipoInstalacao =="C":
    if quantidadeKWh > 5000:
        
        valorPagar = quantidadeKWh * 0.55
    else:
        valorPagar = quantidadeKWh * 0.60
    print (f"O valor a ser pago será R${valorPagar:.2f}")

else:
    print("Digite um tipo de instalação válido")
    
