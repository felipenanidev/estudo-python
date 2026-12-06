# Chefão 11.C · Catálogo de renders 2.0

O chefão do [Mundo 11 · Python intermediário](..).

> **Fica fora desta pasta:** ele é feito no próprio `catalogo-de-renders`, pela branch `feat/catalogo-2` e o pull request. O README dele ganha a seção do que mudou desde o Mundo 7. Esta pasta só marca o lugar no mapa.

O catálogo do Mundo 7 funciona, mas está escrito como iniciante.

## Precisa cumprir

- Os dicionários e tuplas que vêm do banco trocados por dataclasses: `Projeto` e `Render`.
- Dicas de tipo em todas as funções e métodos.
- Uma interface `RepositorioDeRenders` (classe abstrata) com um método pra cada operação que o app usa: cadastrar projeto, registrar render, listar os renders de um projeto, mudar o status, apagar e os dois relatórios.
- Duas implementações: `RepositorioSQLite` (o banco de verdade) e `RepositorioEmMemoria` (uma lista, pra testes).
- O `App` recebendo o repositório pronto, em vez de criar o banco lá dentro. Trocar SQLite por memória é uma linha.
- Um decorador `@cronometro` mostrando quanto tempo cada método do repositório levou.
- Um `testes.py` com `assert` usando o repositório em memória.

A missão completa (passo a passo, testes e checklist de vitória) fica no painel do roteiro.
