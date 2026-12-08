#autorize a compra se `(aberto && disponivel) || autorizacaoEmergencial`. Teste um caso em que a cantina está fechada, mas existe autorização.

aberto = False
disponivel = False
autorizacao_emergencial = True

compra_autorizada = (aberto and disponivel) or autorizacao_emergencial
print(compra_autorizada)  # Saída: True