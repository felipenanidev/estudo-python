#Fixação adicional: Bloqueie acesso se conta suspensa ou senha inválida.

conta_suspensa = False
senha_valida = False

acesso_bloqueado = conta_suspensa or not senha_valida
print(acesso_bloqueado)