#Fixação adicional: Autorize login somente com senha válida e usuário ativo.

senha_valida = False
usuario_ativo = True

senha_valida = input("Digite a senha: ")

if senha_valida == "PalmeirasCampeao":
    senha_valida = True
else:
    senha_valida = False
    print("Digite a senha correta")

login_autorizado = senha_valida and usuario_ativo
print(login_autorizado)