# Escreva uma função que leia uma opção do usuário e só a aceite se estiver entre as opções válidas,
# repetindo a pergunta se for inválida.
def ler_opcao(validas):
    validas = validas.lower()
    opcao = input("Digite a opção desejada: ").lower()

    if opcao in validas:
        return opcao
    else:
        print("Opção inválida. Tente novamente.")
        return ler_opcao(validas)

escolhida = ler_opcao("abc")
print(f"A opção escolhida foi {escolhida}")

