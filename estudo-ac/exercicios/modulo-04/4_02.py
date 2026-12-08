#Igualdade: explique e teste a diferença entre 10 === "10" e 10 == "10".

"""Fui pesquisar para entender e não existe esse operador em python, a resposta que obtive foi a seguinte:
Conclusão: Exato. O operador === não existe em Python (gera SyntaxError). 
O motivo é simples: o Python tem tipagem forte e não faz conversão automática entre tipos diferentes durante uma comparação — na prática, o == do Python já funciona com o rigor do === do JavaScript para tipos distintos, retornando False em 10 == "10".

Python
# Igualdade: explique e teste a diferença entre 10 === "10" e 10 == "10".

# print(10 === "10")  # Erro: SyntaxError (o operador === não existe em Python)

print(10 == "10")       # Saída: False (Python não converte string para número sozinho)
print(10 == int("10"))  # Saída: True  (só dá True se você converter explicitamente)
A diferença real entre as duas linguagens
JavaScript (Tipagem fraca / coerção): No 10 == "10", o JS converte o texto "10" para número por baixo dos panos e devolve true. Por isso ele precisou criar o === para impedir essa conversão e exigir que valor e tipo fossem iguais.

Python (Tipagem forte): Para o Python, o inteiro 10 e o texto "10" são coisas completamente diferentes e nunca serão considerados iguais sem você mandar converter antes (int() ou str()). Como o == já não faz gambiarra de tipo, não há necessidade de um operador de igualdade estrita.

Ponto cego ao migrar do JS para o Python
Nunca troque === por is: Um erro comum de quem vem do JavaScript é achar que o operador is do Python equivale ao ===. O is verifica se duas variáveis apontam para o mesmo endereço na memória (identidade de objeto), e não se têm o mesmo valor e tipo. Para comparar valores, use sempre ==.
"""