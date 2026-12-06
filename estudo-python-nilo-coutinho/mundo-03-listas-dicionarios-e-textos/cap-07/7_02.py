#Escreva um programa que leia duas strings e gere uma terceira com os caracteres comuns às duas strings lidas.
#A ordem dos caracteres da string gerada não é importante, mas deve conter todas as letras comuns a ambas


primeira = "AAACTBF"
segunda = "CBT"
terceira = []

for letra in segunda:
    if primeira.find(letra) != -1 and letra not in terceira:
        terceira.append(letra)

terceira.sort()
resultado = "".join(terceira)
print(resultado)