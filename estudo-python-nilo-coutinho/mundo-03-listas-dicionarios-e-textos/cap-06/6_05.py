# Altere o programa da fila de banco (6.7) para que as operações possam ser digitadas juntas (ex.:
# FFFAAAS) e para avisar quando a fila estiver vazia.
último = 10
fila = list(range(1, último + 1))

sair = False
while not sair:
    print(f"\nExistem {len(fila)} clientes na fila")
    print(f"Fila atual: {fila}")
    print("F para adicionar um cliente ao fim da fila,")
    print("""A para realizar o atendimento, 
S para sair.""")
    print("Você pode digitar vários comandos juntos, por exemplo: FFFAAAS")

    operação = input("Operação:").upper()

    for letra in operação:
        if letra == "A":
            if len(fila) > 0:
                atendido = fila.pop(0)
                print(f"Cliente {atendido} atendido")
            else:
                print("Fila vazia! Ninguém para atender.")
        elif letra == "F":
            último += 1
            fila.append(último)
        elif letra == "S":
            print ("Você saiu!")
            sair = True
            break
        else:
            print(f"Operação inválida: {letra}")