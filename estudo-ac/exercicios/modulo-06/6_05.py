#Do...while: crie um menu simulado por uma sequência de opções, encerrando ao encontrar "sair".

opcoes = ["principal", "configurações", "som", "privacidade", "canais",  "ajuda", "sair"]
indice = 0

while True:
    selecao = opcoes[indice].strip().lower()
    print(f"Acessando menu: {selecao}")
    indice += 1

    if selecao == "sair" or indice >= len(opcoes):
        break