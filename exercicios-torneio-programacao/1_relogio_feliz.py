#Vou começar declarando as listas e alimentando elas com os inputs.

lista_hora =[]
lista_minutos =[]
entradas = 3
entrada_atual = 1

#mais pra frente percebi a necessidade de criar essas condições

sorri_direita_hora = False
sorri_esquerda_hora = False
sorri_direita_minuto = False
sorri_esquerda_minuto = False

#Aqui eu vou criar duas listas para comparar cada indice de forma paralela
#Aqui funcionou o try e o except, só que ele está voltando para a hora, mas não sei como resolver isso agora
while entradas > 0:
    try:
        valor_hora = int(input(f"Digite o valor da hora / entrada {entrada_atual}: ")) #percebi que fica mais legal eu colocar a entrada atual para eu saber em qual posição do contador eu estou, então vou criar uma varial de entrada atual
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

    lista_hora.append(valor_hora)
    lista_minutos.append(valor_minuto)
    entradas -= 1
    entrada_atual += 1

    print(lista_hora, lista_minutos)
    
#No primeiro momento eu pensei em fazer dois for, mas ai eu estava perdendo a sincronia, então fui pesquisar um jeito de rodar o for em duas listas diferentes ao mesmo tempo, então encontrei a função zip
    
for hora, minuto in zip(lista_hora, lista_minutos):
# Aqui eu estava tendo problemas onde sempre estava positivo a cada laço, com o print percebi que ele nunca voltava, então zerei eles a cada volta
    sorri_esquerda_hora = False
    sorri_direita_minuto = False
    sorri_esquerda_minuto = False

#Aqui eu estava tendo problemas com o 12, estava ficando nos dois estados, então peguei o módulo dele para 12, transformando ele em 0 quando em 12
    hora_relogio = hora % 12

#Verificação da posição da hora
    if (hora_relogio == 9 and minuto > 0) or (9 < hora_relogio < 12):
        sorri_esquerda_hora = True
    elif (hora_relogio == 0 and minuto > 0) or (0 < hora_relogio < 3):
        sorri_direita_hora = True

#Verificação da posição dos minutos
    if 45 < minuto < 60:
        sorri_esquerda_minuto = True
    elif 0 < minuto < 15:
        sorri_direita_minuto = True

#Aqui a condição para que eles não estejam virado para o mesmo lado
#Eu tinha aprendido a usar o 2f, mas ficava com muito 00000, ai descobri que tem o 02d, para preencher com 0
    if (sorri_esquerda_hora and sorri_direita_minuto) or (sorri_direita_hora and sorri_esquerda_minuto):
        print(f"O relógio sorri as {hora}h {minuto:02d}m")
    else:
        print(f"O relógio não sorri as {hora}h {minuto:02d}m")
        
        
"""
Fiz o seguinte teste
[[13, 45, 30]] [[78, 90, 67]]
O relógio não sorri as 13h 78m
O relógio não sorri as 45h 90m
O relógio não sorri as 30h 67m

Ai percebi que vou ter que colocar limites e talvez try and except para bloquear isso


TEMPO : 01h01m
"""
