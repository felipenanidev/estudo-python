# Chefão 4.C · Orçamentador 2.0

O chefão do [Mundo 4 · Funções](..).

O orçamentador do Mundo 2 funciona, mas está todo num bloco só e quebra se alguém digitar uma letra.

## Precisa cumprir

- `regras.py`, só com as contas (sem `input` nem `print`): o dicionário de preços `{1: 150, 2: 250, 3: 400}` e as funções `preco_base`, `aplicar_urgencia`, `aplicar_pix` e `calcular_orcamento(segundos, complexidade, urgente=False, pix=False)`.
- `app.py`, a conversa com a pessoa: usa as funções de pergunta do subchefão "Funções que validam", agora com `try` e `except`.
- Os orçamentos da sessão guardados numa lista de dicionários, e o resumo feito com `sum`, `max` e uma list comprehension.
- `testes.py`, que confere os 3 casos de teste do Mundo 2 e mostra `True` ou `False` pra cada um.
- Nenhuma resposta errada quebra o programa.

## Entrega

O `regras.py`, o `app.py`, o `testes.py` e o `README.md`, nesta pasta.
Quando terminar, troque este texto pelo README do seu projeto: o que ele faz, como rodar e as decisões que você tomou.

A missão completa (passo a passo, testes e checklist de vitória) fica no painel do roteiro.
