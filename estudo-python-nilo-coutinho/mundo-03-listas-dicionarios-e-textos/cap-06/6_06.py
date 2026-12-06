# Altere o programa da fila de banco para trabalhar com duas filas: A e B atendem as filas 1 e 2, F e
# G adicionam clientes ao fim de cada fila.
último = 10
fila1 = list(range(1, último + 1))
fila2 = list(range(1, último + 1))

sair = False
while not sair:
    print(f"\nExistem {len(fila1)} clientes na fila")
    print(f"\nExistem {len(fila2)} clientes na fila")
    print(f"Fila atual: {fila1}")
    print(f"Fila atual: {fila2}")
    print("A para realizar o atendimento na fila 1")
    print("B para realizar o atendimento na fila 2")
    print("F para adicionar um cliente ao fim da fila 1,")
    print("G para adicionar um cliente ao fim da fila 2,")
    print ("S para sair.")
    print("Você pode digitar vários comandos juntos, por exemplo: FFFAAAS")

    operação = input("Operação:").upper()

    for letra in operação:
        if letra == "A":
            if len(fila1) > 0:
                atendido = fila1.pop(0)
                print(f"Cliente {atendido} atendido na fila 1")
            else:
                print("Fila 1 vazia! Ninguém para atender.")
        elif letra == "B":
            if len(fila2) > 0:
                atendido = fila2.pop(0)
                print(f"Cliente {atendido} atendido na fila 2")
            else:
                print("Fila 2 vazia! Ninguém para atender.")
        elif letra == "F":
            último += 1
            fila1.append(último)
        elif letra == "G":
            último += 1
            fila2.append(último)
        elif letra == "S":
            print("Você saiu!")
            sair = True
            break
        else:
            print(f"Operação inválida: {letra}")