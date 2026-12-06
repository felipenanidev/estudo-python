# Escreva um programa que leia a distância a percorrer (em km) e a velocidade média esperada (em km/h)
# e calcule o tempo da viagem em horas e minutos.
print("Vamos calcular o tempo da sua viagem :)")

distancia = float(input("Digite a distância a ser percorrida em KM: "))
velocidade_media = float(input("Digite a velocidade média esperada em KM/h: "))

tempo_decimal = distancia / velocidade_media

# Converte o tempo total de horas para minutos inteiros
total_minutos = int(tempo_decimal * 60)

# Separa as horas cheias e os minutos que sobraram
horas = total_minutos // 60
minutos = total_minutos % 60

print(f"O tempo de viagem será aproximadamente {horas}h {minutos}min")