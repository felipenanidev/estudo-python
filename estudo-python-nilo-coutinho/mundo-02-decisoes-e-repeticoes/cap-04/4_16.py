# Escreva um programa que leia a média de um aluno e diga se ele foi reprovado (até 4), ficou de
# recuperação (até 7) ou foi aprovado.
media = int(input("Digite o valor da média: "))

if media <= 4:
    print("Você reprovou")
elif media <= 7:
    print("Você ficou de recuperação")
else:
    print("Você passou !")