# Chefão 5.C · Organizador de renders

O chefão do [Mundo 5 · Arquivos](..).

> **Fica fora desta pasta:** ele vira o seu primeiro repositório próprio, o `organizador-de-renders`, com o código, o `criar_teste.py` e o `README.md`. É um dos que viram portfólio. Esta pasta só marca o lugar no mapa.

A pasta de renders do estúdio virou um caos: sequências misturadas, frames faltando e ninguém sabe o que está completo.

## Precisa cumprir

- Rodar com `python organizar.py renders` (a pasta vem pela linha de comando).
- Percorrer a pasta e as subpastas e agrupar os arquivos por sequência: o nome antes do número do frame, como em `SQ01_P010_v001.0001.png`.
- Pra cada sequência: o primeiro e o último frame, quantos existem e quais faltam.
- Listar à parte os arquivos fora do padrão, sem quebrar.
- Gravar `relatorio.json` com a data e a hora de geração.
- Com `--renomear`, padronizar os números de frame pra 4 dígitos. Sem essa opção, só mostrar o que faria (o modo seguro).
- Pasta inexistente: mensagem clara, sem traceback.
- Um script `criar_teste.py` que monta a pasta de teste.

A missão completa (passo a passo, testes e checklist de vitória) fica no painel do roteiro.
