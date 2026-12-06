# Escreva um programa com um menu (A adição, S subtração, D divisão, M multiplicação, Z sair) que,
# conforme a operação escolhida, imprima a tabuada completa de 1 a 10 por 1 a 10.
while True:
    operacao = input("""Bem vindo(a) ao menu.
    Digite a letra para selecionar a operação desejada.
    Adição : A
    Subtração : S
    Divisão : D
    Multiplicação : M
    Sair : Z
    Digite : """).upper()

    if operacao == "Z":
        print("Você saiu")
        
    elif operacao == "A" or operacao == "S" or operacao == "D" or operacao == "M":
        tabuada = 1
        while tabuada <= 10:
            numero = 1
            while numero <= 10:
                if operacao == "A":
                    operador = "+"
                    resultado = tabuada + numero
                elif operacao == "S":
                    operador = "-"
                    resultado = tabuada - numero
                elif operacao == "D":
                    operador = "/"
                    resultado = tabuada / numero
                else:
                    operador = "*"
                    resultado = tabuada * numero
                print(f"{tabuada} {operador} {numero} = {resultado:5.2f}")
                numero += 1
            tabuada += 1
    else:
        print("Digite uma operação válida")
