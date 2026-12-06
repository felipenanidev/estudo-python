velocidade = int(input("Qual que foi a velocidade do carro? "))

if velocidade > 80:
    valor_da_multa = (velocidade-80)*5
    print (f"A velocidade foi {velocidade:.2f}KM/h, vai tomar uma multinha pra largar de ser trouxa")
    print (f"O valor da multa é {valor_da_multa:.2f}R$")
    
else:
    print("Parabéns, você está dentro da lei, não vai tomar multa hoje")
    