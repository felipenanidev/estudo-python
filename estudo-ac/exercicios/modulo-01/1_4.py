#Investigação: compare typeof null, typeof [] e Array.isArray([]). Explique a diferença.

nulo = None
lista = []

print(type(nulo))               # Saída: <class 'NoneType'>
print(type(lista))              # Saída: <class 'list'>
print(isinstance(lista, list))  # Saída: True