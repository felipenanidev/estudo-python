def tamanho_string(pergunta, minimo, maximo):
    while True:
        v = input(pergunta)
        min_carac = int(input("Mínimo de caracteres: "))
        max_carac = int(input("Máximo de caracteres: "))
        if len(v) < min_carac or len(v) > max_carac:
            print(f"Valor inválido. Digite uma palavra que esteja entre no minimo {min_carac} e no máximo {max_carac} caracteres.")
        else:
            return v

palavra = tamanho_string("Digite a palavra: ", 3, 10)
print(f"Palavra aceita: {palavra}")

