# Questão 2 da Shipay: a consulta com o ORM

Questão do teste da Shipay, no [Mundo 12 · APIs com FastAPI](..).

> **Fica fora desta pasta:** ela vai na pasta `q2_orm/` do `shipay-backend-challenge`. Esta pasta só marca o lugar no mapa.

"Utilizando a mesma estrutura do banco de dados da questão anterior, reescreva a consulta anterior utilizando um ORM de sua preferência, com a query language padrão do ORM adotado."

## Precisa cumprir

- Os models do SQLAlchemy pras 4 tabelas do teste: `User`, `Role`, `Claim` e a ligação `user_claims`.
- A consulta da questão 1 reescrita com o `select()` do SQLAlchemy, com as mesmas decisões (usuário sem permissões e permissões inativas).
- Um teste com pytest que cria dados de exemplo e confere o resultado.
- No README, a SQL que o SQLAlchemy gera, comparada com a sua da questão 1.

A missão completa (passo a passo, testes e checklist de vitória) fica no painel do roteiro.
