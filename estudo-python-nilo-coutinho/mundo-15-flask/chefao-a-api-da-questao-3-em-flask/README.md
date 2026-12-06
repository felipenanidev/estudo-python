# Chefão 15.C · A API da questão 3 em Flask

O chefão do [Mundo 15 · Flask](..).

> **Fica fora desta pasta:** ela vai na pasta `app_flask/` do `shipay-backend-challenge`, ao lado do `app/`. Esta pasta só marca o lugar no mapa.

A vaga pede Flask e FastAPI: a mesma rota do papel do usuário, agora em Flask, pra comparar os dois na entrevista.

## Precisa cumprir

- `GET /roles/<int:role_id>` com as mesmas respostas da versão FastAPI: 200 com o papel e 404 com a mensagem.
- Os models das 4 tabelas do teste, agora com Flask-SQLAlchemy.
- O projeto organizado como o livro ensina, com models, rotas e configuração separados.
- Os mesmos casos de teste, com pytest e o cliente de teste do Flask: 200, 404 e o id que não é número.
- No README do `app_flask/`, uma tabela comparando Flask e FastAPI em 5 pontos: validação dos dados, documentação automática, como se escreve o teste, código assíncrono e linhas de código pra mesma rota.

A missão completa (passo a passo, testes e checklist de vitória) fica no painel do roteiro.
