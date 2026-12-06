#E lógico: teste as quatro combinações possíveis de cantinaAberta e produtoDisponivel.

# 1. Aberta e Disponível
cantina_aberta = True
produto_disponivel = True
print(cantina_aberta and produto_disponivel)

# 2. Aberta e Indisponível
cantina_aberta = True
produto_disponivel = False
print(cantina_aberta and produto_disponivel)

# 3. Fechada e Disponível
cantina_aberta = False
produto_disponivel = True
print(cantina_aberta and produto_disponivel)

# 4. Fechada e Indisponível
cantina_aberta = False
produto_disponivel = False
print(cantina_aberta and produto_disponivel)