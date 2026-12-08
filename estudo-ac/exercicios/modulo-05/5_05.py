#Desafio: conceda benefício somente se clienteAtivo && totalCompra >= 30; diferencie mensagens de inelegibilidade por status e por valor.

while True:
    clienteAtivo = input("Digite S se o cliente está ativo e N para não ativo: ").strip().upper()
    if clienteAtivo not in ("S", "N"):
        print("Entrada inválida. Digite S ou N.")
        continue
    clienteAtivo = (clienteAtivo == "S")  # Transforma "S" em True e "N" em False
    break

while True:
    valorCompra = input("Digite o valor da compra: ").strip()
    try:
        total = float(valorCompra)
        if total < 0:
            print("O valor da compra não pode ser negativo.")
            continue
        break
    except ValueError:
        print("Entrada inválida. Digite um número.")

if clienteAtivo and total >= 30:
    beneficioConcedido = True
    print(f"Benefício concedido! ({beneficioConcedido})")
elif not clienteAtivo:
    beneficioConcedido = False
    print(f"Inelegível por status: o cliente não está ativo. ({beneficioConcedido})")
else:
    beneficioConcedido = False
    print(f"Inelegível por valor: compra de R$ {total:.2f} é menor que R$ 30.00. ({beneficioConcedido})")