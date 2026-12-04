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
    
