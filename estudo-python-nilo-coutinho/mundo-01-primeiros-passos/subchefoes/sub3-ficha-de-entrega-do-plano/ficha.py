# Subchefão 1.3 (Ficha de entrega do plano): leia o nome do animador, o número do shot, os frames
# entregues e os esperados, e diga se a entrega veio com frames a mais, faltando ou completa.
nome_animador = input("Qual é o nome do animador?")
numero_shot = input("Qual é o numero do shot?")
frames_entregues = int(input("Quantos frames ele entregou?"))
frames_esperados = int(input("Qual é a quantidade de frames esperados?"))

if frames_entregues > frames_esperados:
    print("O", nome_animador, "no shot", numero_shot, "entregou frames a mais")
elif frames_entregues < frames_esperados:
    print("O", nome_animador, "no shot", numero_shot, "faltam frames")
else:
    print("O", nome_animador, "no shot", numero_shot, "entrega completa")