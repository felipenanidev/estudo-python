#Fixação adicional: Teste desigualdade estrita entre 5 e "5".

# print(5 !== "5")  # Erro: SyntaxError (o operador !== não existe em Python)

print(5 != "5")       # Saída: True (inteiro 5 é diferente da string "5")
print(5 != int("5"))  # Saída: False (após converter para inteiro, os valores são iguais)