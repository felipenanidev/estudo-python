# Chefão 9.C · Questão 1 do teste técnico: consulta SQL

O chefão do [Mundo 9 · SQL a fundo](..).

> **Fica fora desta pasta:** ela vai no repositório privado `backend-challenge` (que junta as 8 respostas até o Mundo 19), na pasta `q1_sql/`, com o `consulta.sql`. Esta pasta só marca o lugar no mapa.

"Construa uma consulta SQL que retorne o nome, e-mail, a descrição do papel e as descrições das permissões/claims que um usuário possui."

## Precisa cumprir

- Uma consulta que traz, pra cada usuário, o nome, o e-mail, a descrição do papel e as descrições das permissões.
- Uma decisão escrita: o usuário sem nenhuma permissão aparece ou não? (`INNER JOIN` ou `LEFT JOIN`.)
- Outra decisão escrita: as permissões inativas (`active = false`) entram ou não?
- Uma versão que filtra um usuário específico.
- O resultado rodado no PostgreSQL, com os dados de exemplo, colado no README.

A missão completa (passo a passo, testes e checklist de vitória) fica no painel do roteiro.
