# 1. Fixação adicional: Identifique se duas quantidades são iguais após conversão explícita de "8".

quantidade_texto = "8"
quantidade_numero = 8

# Antes da conversão (tipos diferentes: str != int)
print(quantidade_texto == quantidade_numero)  # False

# Após conversão explícita para inteiro
quantidade_convertida = int(quantidade_texto)
print(quantidade_convertida == quantidade_numero)  # True