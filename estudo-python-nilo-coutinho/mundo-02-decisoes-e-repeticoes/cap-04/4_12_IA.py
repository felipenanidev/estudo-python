# Mesmo enunciado do 4.12 (conta de energia por tipo de instalação), em uma versão revisada com ajuda
# de IA: valida o tipo de instalação logo no início.
quantidadeKWh = float (input("Digite a quantidade de KW/h: "))
print ("Digite qual o tipo de instalação")
tipoInstalacao = input ("(R) para residências , (I) para indústrias e (C) para comércios: ").upper()

if tipoInstalacao not in ("R", "I", "C"):
    print("Digite um tipo de instalação válido")
else:
    if tipoInstalacao == "R":
        if quantidadeKWh > 500:
            valorPagar = quantidadeKWh * 0.65
        else:
            valorPagar = quantidadeKWh * 0.40
    elif tipoInstalacao == "I":
        if quantidadeKWh > 1000:
            valorPagar = quantidadeKWh * 0.55
        else:
            valorPagar = quantidadeKWh * 0.60
    else:
        if quantidadeKWh > 5000:
            valorPagar = quantidadeKWh * 0.55
        else:
            valorPagar = quantidadeKWh * 0.60
    print(f"O valor a ser pago será R${valorPagar:.2f}")