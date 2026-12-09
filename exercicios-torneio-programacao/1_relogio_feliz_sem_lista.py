"""Bom, estou pensando em criar uma função para fazer a verificação dentro do loop, ao invés de repetir para cada caso.
   e por fim , depois de verificado, vou dar print com if else
   vou tentar reaproveitar estruturas do código anterior e transformar nesse novo pensamento.

"""
#Então comecei com a função, que vai ter o trabalho de verificar a posição dos números
def verificar_sorriso(valor_hora, valor_minuto):
    sorri_direita_hora = False
    sorri_esquerda_hora = False
    sorri_direita_minuto = False
    sorri_esquerda_minuto = False

    hora = valor_hora % 12

    # Verificação da posição da hora
    if (hora == 9 and valor_minuto > 0) or (9 < hora < 12):
        sorri_esquerda_hora = True
    elif (hora == 0 and valor_minuto > 0) or (0 < hora < 3):
        sorri_direita_hora = True

    # Verificação da posição dos minutos
    if 45 < valor_minuto < 60:
        sorri_esquerda_minuto = True
    elif 0 < valor_minuto < 15:
        sorri_direita_minuto = True

    return (sorri_esquerda_hora and sorri_direita_minuto) or (sorri_direita_hora and sorri_esquerda_minuto) # Aqui ela me retorna se vai ser verdadeiro ou falso

#vamos começar com os contadores

entradas = 3
entrada_atual = 1

# aquisição dos dados no loop pré definido com 3 repetições. Aqu iaté poderia pedir pro usuário quantas vezes ele quer verificar.

while entradas > 0:
    try:
        valor_hora = int(input(f"Digite o valor da hora / entrada {entrada_atual}: "))
        if valor_hora < 0 or valor_hora > 12:
            print("A hora precisa estar entre 0 e 12.")
            continue

        valor_minuto = int(input(f"Digite o valor do minuto / entrada {entrada_atual}: "))
        if valor_minuto < 0 or valor_minuto > 59:
            print("O minuto precisa estar entre 0 e 59.")
            continue
        

    except ValueError:
        print("Entrada inválida! Digite apenas números inteiros.")
        continue
    
    #Aqui vou pegar uma variável para ver o resultado chamando a nossa função.
    resultado = verificar_sorriso(valor_hora, valor_minuto)

    # como ja temos a verificação, aqui vamos imprimir se o relógio sorri ou não
    if resultado:
        print(f"O relógio sorri as {valor_hora}h {valor_minuto:02d}m")
    else:
        print(f"O relógio não sorri as {valor_hora}h {valor_minuto:02d}m")
    
    entradas -= 1
    entrada_atual += 1

#TEMPO : 37m36s

