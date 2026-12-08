#Desafio: projete três regras independentes de um sistema de matrículas usando &&, || e !; registre a tabela-verdade de cada regra.

# Regra 1 (and): Matrícula regular exige documentação entregue E taxa paga
print("--- Regra 1: docs_entregues and taxa_paga ---")
print(True and True)    # True
print(True and False)   # False
print(False and True)   # False
print(False and False)  # False

# Regra 2 (or): Isenção de taxa se for bolsista OU baixa renda
print("--- Regra 2: eh_bolsista or baixa_renda ---")
print(True or True)     # True
print(True or False)    # True
print(False or True)    # True
print(False or False)   # False

# Regra 3 (not): Matrícula bloqueada se NÃO tiver vaga disponível
print("--- Regra 3: not vaga_disponivel ---")
print(not True)         # False
print(not False)        # True