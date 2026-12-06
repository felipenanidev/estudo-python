# Chefão 7.C · Catálogo de renders no SQLite

O chefão do [Mundo 7 · Banco de dados com SQLite](..).

> **Fica fora desta pasta:** ele vira o repositório próprio `catalogo-de-renders`, com os arquivos e o `README.md`. Esta pasta só marca o lugar no mapa.

O estúdio quer saber pra onde vai o tempo de render.

## Precisa cumprir

- Criar as tabelas se não existirem, e um `dados_exemplo.py` que insere 2 projetos e 10 renders.
- Menu pra cadastrar projeto, registrar render, listar os renders de um projeto, mudar o status de um render e apagar um render.
- Recusar render de projeto que não existe e status fora dos dois válidos.
- Relatório 1: por projeto, a quantidade de renders e o total de minutos (`JOIN` e `GROUP BY`).
- Relatório 2: os minutos de render por mês.
- O código separado em `banco.py` (só funções que falam com o SQLite) e `app.py` (o menu).
- `?` em todas as consultas.

A missão completa (passo a passo, testes e checklist de vitória) fica no painel do roteiro.
