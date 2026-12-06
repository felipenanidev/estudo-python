# Uma empresa de transporte cobra R$ 0,50 por km em viagens de até 200 km e R$ 0,45 por km nas viagens
# acima disso. Escreva um programa que leia a distância e imprima o valor da passagem.
distancia = float (input("Qual é a distancia que o passageiro deseja percorrer? "))

if distancia > 200:
    total_corrida = distancia*0.45
    print(f"A taxa para viagens maiores que 200KM é de R$0,45 por KM")
    print(f"O total da corrida fica R${total_corrida:5.2f}")
    
else:
    total_corrida = distancia*0.5
    print(f"A taxa para viagens menores que 200KM é de R$0,50 por KM")
    print(f"O total da corrida fica R${total_corrida:5.2f}")