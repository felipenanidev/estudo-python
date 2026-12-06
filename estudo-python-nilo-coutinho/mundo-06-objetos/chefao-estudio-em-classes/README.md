# Chefão 6.C · Estúdio em classes

O chefão do [Mundo 6 · Objetos](..).

O estúdio cresceu e o orçamentador virou um sistema de pedidos.

## Precisa cumprir

- `Cliente`, com nome e e-mail.
- `Pedido`, com cliente, descrição, segundos, complexidade, um número gerado por um atributo de classe (1, 2, 3...) e o status `aberto` ou `pago`.
- No `Pedido`, os métodos `total()`, com as regras de preço do Mundo 2 e o valor arredondado em 2 casas, e `registrar_pagamento(valor)`.
- `PedidoUrgente`, herdeiro de `Pedido`, que muda só o multiplicador de urgência (mais 30%).
- `Estudio`, que controla a lista de pedidos: `adicionar`, `buscar_por_cliente` e `total_a_receber` (só os abertos).
- Duas exceções suas: `PedidoInvalido` (segundos menor ou igual a zero, ou complexidade fora de 1 a 3) e `PagamentoInvalido` (valor diferente do total, ou pedido já pago).
- Um `main.py` que monta um estúdio de exemplo, mostra os totais e trata as exceções com mensagens claras.

## Entrega

Os arquivos das classes, o `main.py` e o `README.md`, nesta pasta.
Quando terminar, troque este texto pelo README do seu projeto: o que ele faz, como rodar e as decisões que você tomou.

A missão completa (passo a passo, testes e checklist de vitória) fica no painel do roteiro.
