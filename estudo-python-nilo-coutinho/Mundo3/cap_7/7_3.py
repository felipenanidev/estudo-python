#Escreva um programa que leia duas strings e gere uma terceira com os caracteres que aparecem em uma delas.
#A ordem dos caracteres da string gerada não é importante, mas deve conter todas as letras comuns a ambas


primeira = "CTA"
segunda = "ABC"
terceira = []

# 1. Pega o que existe só na primeira
for letra in primeira:
    if letra not in segunda and letra not in terceira:
        terceira.append(letra)

# 2. Pega o que existe só na segunda
for letra in segunda:
    if letra not in primeira and letra not in terceira:
        terceira.append(letra)
        
terceira.sort()
resultado = "".join(terceira)
print(resultado)  # Saída: TB