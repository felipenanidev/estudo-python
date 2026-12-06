# Escreva um programa que leia dois números e a operação desejada (+, -, / ou *) e imprima o
# resultado, tratando a divisão por zero e operações inválidas.
numero_1 = float (input("Digite o primeiro numero: "))
numero_2 = float (input("Digite o segundo numero: "))

print ("Digite qual operação você quer fazer")
operacao = input("(+) , (-) , (/) ou (*): ")

if operacao == "+" :
    soma = numero_1 + numero_2
    print(f"A operação escolhida foi a soma, a soma dos dois números é {soma}")
elif operacao == "-":
    subtracao = numero_1 - numero_2
    print(f"A operação escolhida foi a subtração, a subtração dos dois números é {subtracao}")
elif operacao == "/":
    if numero_1 == 0 or numero_2 == 0:
        print ("Não podemos trabalhar com o número zero na divisão, tente novamente")
    else:
        divisao = numero_1 / numero_2
        print(f"A operação escolhida foi a divisão, a divisão dos dois números é {divisao}")
elif operacao == "*":
    multiplicacao = numero_1 * numero_2
    print(f"A operação escolhida foi a multiplicação, a multiplicação dos dois números é {multiplicacao}")
else:
    print("Digite uma operação valida")