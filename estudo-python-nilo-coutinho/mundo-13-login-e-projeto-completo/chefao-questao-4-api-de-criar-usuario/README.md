# Chefão 13.C · Questão 4 do teste técnico: API de criar usuário

O chefão do [Mundo 13 · Login e projeto completo](..).

> **Fica fora desta pasta:** ela vai na mesma API da questão 3 (`app/` e `tests/` do `backend-challenge`). Esta pasta só marca o lugar no mapa.

"Construa uma API REST que irá criar um usuário. Os campos obrigatórios serão nome, e-mail e papel do usuário. A senha será um campo opcional; caso o usuário não informe uma senha, o serviço da API deverá gerar essa senha automaticamente."

## Precisa cumprir

- `POST /users` com `name`, `email`, `role_id` e `password` opcional. Sucesso: 201.
- Sem senha: uma senha forte gerada com o módulo `secrets` (nunca com `random`).
- Só o hash da senha no banco, como a aula 6 ensina. A senha pura nunca vai pro banco nem pros logs.
- Uma decisão escrita: como a pessoa fica sabendo da senha gerada (por exemplo, devolvida uma única vez na resposta).
- Validações: e-mail em formato válido, `role_id` que existe e e-mail ainda não cadastrado (409 se já estiver).
- O `created_at` preenchido pelo servidor.
- Testes: com senha, sem senha (o hash salvo não é a senha), e-mail repetido, papel inexistente e campo obrigatório faltando.

A missão completa (passo a passo, testes e checklist de vitória) fica no painel do roteiro.
