# Programa 8.23: Jogo do alienígena
import random

vida_jogador = 100
árvore = random.randint(1, 100)
dano_jogador = random.randint(5, 10)
tentativa = 0


print("Um alienígena está escondido atrás de uma árvore")
print("Cada árvore foi numerada de 1 a 100.")
print("Você tem 3 tentativas para adivinhar em que árvore")
print("o alienígena se esconde.")
print(árvore) # Remova esta linha para tornar o jogo mais interessante :-D


while vida_jogador > 0:
    dano_jogador = random.randint(5, 20)
    print(f"Sua vida atual é {vida_jogador}")
    if vida_jogador <= 0:
        print(f"Você morreu!")
        break
    palpite = int(input(f"Árvore {tentativa}: "))
    tentativa += 1
    if palpite == árvore:
        print(f"Você acertou na {tentativa}\u00AA tentativa")
        break

    else:
        vida_jogador = vida_jogador - dano_jogador
        print(f"Você tomou {dano_jogador}, sua vida agora é de {vida_jogador}")
    
    if palpite > árvore:
        print("Muito alto")
    else:
        print("Muito baixo")
else:
    print("Você não conseguiu acertar.")
    print(f"O alienígena estava na árvore {árvore}")