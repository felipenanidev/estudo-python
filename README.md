# estudo-python

Meu diário de estudo de Python, do zero ao back-end. Aqui ficam os exercícios do livro *Introdução à Programação com Python*, do Nilo Ney Coutinho Menezes, e as missões de cada mundo do meu roteiro de estudo.

Venho de 6 anos de animação 3D para games e séries. Estudo com um roteiro próprio, um assunto por vez: primeiro a base de Python, depois Git, banco de dados, APIs, testes e nuvem.

## Onde estou

| Mundo | Capítulos do livro | Assunto | Exercícios |
| --- | --- | --- | --- |
| [Mundo 1](Mundo1) | 2 e 3 | Ambiente, variáveis e entrada de dados | 15 + 2 missões |
| [Mundo 2](Mundo2) | 4 e 5 | Condições e repetições | 25 |
| [Mundo 3](Mundo3) | 6 e 7 | Listas e strings | 17 |
| [Mundo 4](Mundo4) | 8 | Funções | 8, em andamento |

## Como está organizado

```
estudo-python/
├── Mundo1/
│   ├── cap_2/            exercícios do capítulo 2
│   ├── cap_3/            exercícios do capítulo 3
│   └── m01_sub*.py       missões (subchefões) do Mundo 1
├── Mundo2/
│   ├── cap_4/
│   └── cap_5/
├── Mundo3/
│   ├── cap_6/
│   └── cap_7/
├── Mundo4/               capítulo 8 (funções)
└── catalogo.json         mapa de todos os exercícios
```

- Cada arquivo tem o número do exercício no livro: `ex_4_10.py` e `5_12.py` são os exercícios 4.10 e 5.12.
- `exemplo_*` e `programa_*` são programas do próprio livro que digitei para estudar.
- `ex_4_12_IA.py` é uma versão do 4.12 feita com IA, que deixei ao lado da minha para comparar os dois jeitos.
- As missões são exercícios do meu roteiro, ambientados num estúdio de animação fictício.

## O catálogo

O `catalogo.json` lista cada curso, capítulo e exercício, com o título e o caminho do arquivo. Ele vai alimentar uma interface com cara de TV de tubo dos anos 90: um menu para escolher o curso, depois o capítulo e o exercício. Quando um exercício novo entra no repositório, ele ganha uma linha no catálogo.

## Como rodar

Com Python 3 instalado, dentro da pasta do repositório:

```
python Mundo2/cap_5/5_22.py
```

## Ferramentas

![Python](https://img.shields.io/badge/Python-2F6493?logo=python&logoColor=white)
![Git](https://img.shields.io/badge/Git-B83A1E?logo=git&logoColor=white)
![VS Code](https://img.shields.io/badge/VS%20Code-0065A9?logo=visualstudiocode&logoColor=white)
