# Estudo de Python · Roteiro em 20 mundos

Aqui ficam os exercícios dos livros e cursos do meu roteiro de estudo, um mundo por pasta, com as missões de cada mundo.

Venho de 6 anos de animação 3D para games e séries. Estudo com um roteiro próprio, um assunto por vez: primeiro a base de Python, depois Git, banco de dados, APIs, testes e nuvem.

## Os mundos

<!-- auto:mundos -->
| Mundo | Fonte | Situação |
| --- | --- | --- |
| [0 · Preparação](mundo-00-preparacao) | Nilo, cap. 2, e Pro Git | concluído |
| [1 · Primeiros passos](mundo-01-primeiros-passos) | Nilo, caps. 1 a 3 | concluído |
| [2 · Decisões e repetições](mundo-02-decisoes-e-repeticoes) | Nilo, caps. 4 e 5 | concluído |
| [3 · Listas, dicionários e textos](mundo-03-listas-dicionarios-e-textos) | Nilo, caps. 6 e 7 | concluído |
| [4 · Funções](mundo-04-funcoes) | Nilo, cap. 8 | em andamento |
| [5 · Arquivos](mundo-05-arquivos) | Nilo, cap. 9 | a começar |
| [6 · Objetos](mundo-06-objetos) | Nilo, cap. 10 | a começar |
| [7 · Banco de dados com SQLite](mundo-07-banco-de-dados-com-sqlite) | Nilo, cap. 11 | a começar |
| [8 · Git e GitHub](mundo-08-git-e-github) | Pro Git | a começar |
| [9 · SQL a fundo](mundo-09-sql-a-fundo) | Nield | a começar |
| [10 · Modelagem de dados](mundo-10-modelagem-de-dados) | Heuser | a começar |
| [11 · Python intermediário](mundo-11-python-intermediario) | Python Fluente | a começar |
| [12 · APIs com FastAPI](mundo-12-apis-com-fastapi) | FastAPI do Zero, aulas 1 a 5 | a começar |
| [13 · Login e projeto completo](mundo-13-login-e-projeto-completo) | FastAPI do Zero, aulas 6 a 10 | a começar |
| [14 · Docker e testes automáticos](mundo-14-docker-e-testes-automaticos) | FastAPI do Zero, aulas 11 e 12 | a começar |
| [15 · Flask](mundo-15-flask) | Flask de A a Z | a começar |
| [16 · AWS e alarmes](mundo-16-aws-e-alarmes) | Cloud Practitioner e documentação da AWS | a começar |
| [17 · Código limpo e code review](mundo-17-codigo-limpo-e-code-review) | Código Limpo | a começar |
| [18 · Padrões de projeto](mundo-18-padroes-de-projeto) | Refactoring.Guru | a começar |
| [19 · Reta final](mundo-19-reta-final) | Guia do Scrum e simulações | a começar |
<!-- /auto:mundos -->

## Como cada mundo é organizado

```
mundo-04-funcoes/
├── README.md                        o mapa do mundo
├── cap-08/                          os exercícios do capítulo 8 do livro
├── chefao-orcamentador-2-0/         o chefão do mundo
└── subchefoes/                      as 3 missões bônus
    ├── sub1-funcoes-que-validam/
    ├── sub2-caixa-de-ferramentas-do-animador/
    └── sub3-gerador-de-dados-de-teste/
```

- Cada pasta de capítulo e de missão tem um README dizendo o que é. A missão completa fica no painel do roteiro.
- Missões que viram repositório próprio (como o `organizador-de-renders`) ou que vão no `backend-challenge` também têm pasta aqui, só com o README dizendo onde estão.
- Os mundos sem exercício de capítulo (Git, AWS, leituras) têm só as missões. Os cursos que montam um projeto aula a aula (FastAPI do Zero e Flask de A a Z) têm uma pasta pro projeto.

## Nomes dos arquivos

- Exercício do livro: `5_02.py` é o exercício 5.2. O zero na frente deixa a lista na ordem certa: o `5_02` vem antes do `5_10`.
- Programa do livro, digitado pra estudar: `programa_6_07.py` é o programa 6.7.
- `4_12_IA.py` é uma versão do 4.12 feita com IA, que deixei ao lado da minha pra comparar os dois jeitos.
- As missões são exercícios do meu roteiro, ambientados num estúdio de animação fictício, o Estúdio Quadro a Quadro.

## Como rodar

Com Python 3 instalado, dentro desta pasta:

```
python mundo-02-decisoes-e-repeticoes/cap-05/5_22.py
```

O mapa de todos os exercícios, para a futura interface, fica no [catalogo.json](catalogo.json).
