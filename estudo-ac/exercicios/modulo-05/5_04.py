#Validação: rejeite quantidades negativas ou iguais a zero antes de calcular qualquer preço.


valor_total = 0.0

while True:
    entrada = input("Digite o valor a ser somado (ou E para sair): ").strip().upper()

    if entrada == "E":
        break

    try:
        valor = float(entrada)
    except ValueError:
        print("Entrada inválida. Digite um número ou 'E' para sair.")
        continue

    if valor <= 0:
        print("Digite um valor maior que zero.")
        continue

    valor_total += valor

print(f"Valor total: R$ {valor_total:.2f}")