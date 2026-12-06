# Chefão 12.C · Questão 3 da Shipay: API do papel do usuário

O chefão do [Mundo 12 · APIs com FastAPI](..).

> **Fica fora desta pasta:** ela vai nas pastas `app/` e `tests/` do `shipay-backend-challenge`. A mesma API recebe a questão 4 no Mundo 13. Esta pasta só marca o lugar no mapa.

"Construa uma API REST que irá listar o papel de um usuário pelo Id (role_id)."

## Precisa cumprir

- A sua leitura da questão escrita no README. A mais direta é `GET /roles/{role_id}`, que devolve o papel.
- Sucesso (200): `{"id": 1, "description": "admin"}`.
- Papel que não existe: 404 com mensagem clara. Id que não é número: 422.
- Os models da questão 2 e um schema do Pydantic na resposta.
- Testes com pytest: 200, 404 e 422.
- O projeto organizado como no curso: rotas, schemas, models e banco em arquivos separados.

A missão completa (passo a passo, testes e checklist de vitória) fica no painel do roteiro.
