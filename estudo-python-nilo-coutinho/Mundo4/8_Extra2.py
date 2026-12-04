"""Em um jogo, a pontuação final de cada partida é guardada como um número inteiro positivo. Para criar um código de conferência, o jogo soma todos os dígitos dessa pontuação. Se o resultado da soma ainda tiver mais de um dígito, o jogo repete o processo com o novo número, até sobrar um único dígito.

Escreva uma função recursiva chamada codigo_conferencia que receba um número inteiro positivo n como parâmetro e retorne o código de conferência (um único dígito de 1 a 9, ou 0 caso n seja 0). Não use laços (while ou for) dentro da função, apenas recursão.

Depois, escreva um programa que peça ao usuário a pontuação com input, converta para inteiro, chame a função e imprima o resultado em uma frase.

Exemplo 1:
Entrada: 9875
Cálculo: 9 + 8 + 7 + 5 = 29; depois 2 + 9 = 11; depois 1 + 1 = 2
Saída: O código de conferência é 2

Exemplo 2:
Entrada: 45
Cálculo: 4 + 5 = 9
Saída: O código de conferência é 9

Exemplo 3:
Entrada: 7
Saída: O código de conferência é 7"""

def soma_digitos(n):
    if n == 0:
        return 0
    ultimo = n % 10
    resto = n // 10
    return ultimo + soma_digitos(resto)


def codigo_conferencia(n):
    if n < 10:
        return n
    soma = soma_digitos(n)
    return codigo_conferencia(soma)


pontuacao = int(input("Digite a pontuação: "))
resultado = codigo_conferencia(pontuacao)
print("O código de conferência é", resultado)