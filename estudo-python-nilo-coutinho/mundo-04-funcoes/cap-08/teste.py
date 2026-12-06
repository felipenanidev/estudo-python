# Teste: função com parâmetros padrão que imprime uma barra de caracteres, chamada com listas de
# argumentos.
def barra(n=10, c="*"):
    print (c*n)
    
L = [[5, "-"], [10, "*"],[5]]
for e in L:
    barra(*e)