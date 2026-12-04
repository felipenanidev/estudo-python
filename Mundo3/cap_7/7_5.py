#Escreva um programa que leia duas strings e gere uma terceira, na qual os caracteres da segunda foram retirados da primeira. 

primeira = "AATTGGAA"
segunda = "TG"
terceira = []

for letra in primeira:
    # Se 'letra' NÃO for encontrada em 'segunda' (retorno == -1):
    if segunda.find(letra) == -1:
        terceira.append(letra)
        # adicione 'letra' na lista 'terceira'
        
resultado = "".join(terceira)
print(resultado) 