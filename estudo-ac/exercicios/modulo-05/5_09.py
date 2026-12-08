#Conclusão: Como o Python não possui switch, a solução usa match / case (Python 3.10+), avaliando a operação escolhida para os operandos 8 e 2, sem necessidade de break, e tratando qualquer outro caractere no bloco coringa case _:.


# 1. Fixação adicional: Use switch para operações +, -, * com operandos 8 e 2; trate opção inválida.

operando_1 = 8
operando_2 = 2
operacao = input("Digite a operação (+, -, *): ").strip()

match operacao:
    case "+":
        print(f"{operando_1} + {operando_2} = {operando_1 + operando_2}")
    case "-":
        print(f"{operando_1} - {operando_2} = {operando_1 - operando_2}")
    case "*":
        print(f"{operando_1} * {operando_2} = {operando_1 * operando_2}")
    case _:
        print("Opção inválida. Use apenas +, - ou *.")