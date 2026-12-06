# Subchefão 1.2 (Nota de serviço no terminal): leia os segundos animados e o valor por segundo,
# aplique a alíquota de imposto (6% por padrão, ou outra se o usuário informar) e imprima o valor
# bruto, o imposto e o líquido.
segundos_animados = float(input("Digite a quantidade de segundos animados: "))
valor_segundo = float(input("Quanto é o valor por segundo? "))

aliquota = 0.06
ver_aliquota = input("A alíquota é 6%? Digite S para sim ou N para não: ")

if ver_aliquota.upper() == "N":
    aliquota = float(input("Qual é a alíquota (em %)? ")) / 100

valor_bruto = segundos_animados * valor_segundo
imposto = valor_bruto * aliquota
liquido = valor_bruto - imposto

print(f"O valor bruto é R$ {valor_bruto:.2f}")
print(f"O valor do imposto é R$ {imposto:.2f}")
print(f"O valor líquido é R$ {liquido:.2f}")