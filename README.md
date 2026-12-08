<p align="center">
  <img src="assets/banner.svg" alt="Felipe Nani · Back-end Python · roteiro de estudo em 20 mundos" width="100%">
</p>

<!-- auto:badges -->
<p align="center">
  <img src="https://img.shields.io/badge/Python-3-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python 3">
  <img src="https://img.shields.io/badge/progresso-4%2F20_mundos-2EA043?style=for-the-badge" alt="progresso: 4/20 mundos">
  <img src="https://img.shields.io/badge/mundo_atual-04_%C2%B7_Fun%C3%A7%C3%B5es-FFD43B?style=for-the-badge&labelColor=30363D" alt="mundo atual: 04 · Funções">
  <img src="https://img.shields.io/badge/mentoria-61_exerc%C3%ADcios-1F6FEB?style=for-the-badge" alt="mentoria: 61 exercícios">
  <img src="https://img.shields.io/badge/objetivo-back--end_Python-8957E5?style=for-the-badge" alt="Objetivo: back-end Python">
</p>
<!-- /auto:badges -->

<p align="center">
  <a href="#-sobre">Sobre</a> ·
  <a href="#-o-que-tem-aqui">O que tem aqui</a> ·
  <a href="#%EF%B8%8F-a-jornada">A jornada</a> ·
  <a href="#-como-eu-estudo">Como eu estudo</a> ·
  <a href="#-como-rodar">Como rodar</a>
</p>

---

## 👋 Sobre

Este é o meu diário de estudo de Python, do primeiro `print` até o back-end.

Venho de seis anos de animação 3D para games e séries e estou fazendo a transição para desenvolvimento back-end. Em vez de pular de tutorial em tutorial, montei um roteiro próprio com **20 mundos**. Cada mundo tem um assunto, uma fonte principal, três missões bônus (os *subchefões*) e um projeto de fechamento (o *chefão*).

Tudo o que eu escrevo enquanto estudo fica aqui: os exercícios do livro, os da mentoria e as missões do roteiro.

## 📂 O que tem aqui

| | Pasta | O que é |
| :---: | --- | --- |
| 📘 | [`estudo-python-nilo-coutinho`](estudo-python-nilo-coutinho) | O roteiro principal. Exercícios do livro **Introdução à Programação com Python**, do Nilo Ney Coutinho Menezes, e as missões de cada mundo, organizados em 20 pastas, uma por mundo. |
| 🧑‍🏫 | [`estudo-ac`](estudo-ac) | Os exercícios da mentoria com o [**Antônio Carlos**](https://github.com/acnaweb). Toda terça mostro o que estudei na semana, e ele passa listas próprias e desafios de programação, separados em módulos. |

## 🗺️ A jornada

<!-- auto:jornada -->
```mermaid
flowchart LR
    A["🐍 Base de Python<br/>mundos 0 a 7"]
    B["🛠️ Ferramentas<br/>Git, SQL e modelagem<br/>mundos 8 a 10"]
    C["⚙️ Python intermediário<br/>mundo 11"]
    D["🌐 APIs e web<br/>FastAPI e Flask<br/>mundos 12 a 15"]
    E["☁️ Nuvem e qualidade<br/>AWS, código limpo, padrões<br/>mundos 16 a 18"]
    F["🏁 Reta final<br/>mundo 19"]
    A --> B --> C --> D --> E --> F

    classDef feito fill:#2EA043,stroke:#1A7F37,color:#ffffff
    classDef atual fill:#FFD43B,stroke:#B8860B,color:#1a1a1a
    classDef proximo fill:#21262D,stroke:#484F58,color:#C9D1D9
    class A atual
    class B,C,D,E,F proximo
```

**Progresso:** 🟩🟩🟩🟩🟨⬜⬜⬜⬜⬜⬜⬜⬜⬜⬜⬜⬜⬜⬜⬜

| Mundo | Assunto | Exercícios | Situação |
| :---: | --- | :---: | :---: |
| 00 | [Preparação](estudo-python-nilo-coutinho/mundo-00-preparacao) | — | ✅ |
| 01 | [Primeiros passos](estudo-python-nilo-coutinho/mundo-01-primeiros-passos) | 13 | ✅ |
| 02 | [Decisões e repetições](estudo-python-nilo-coutinho/mundo-02-decisoes-e-repeticoes) | 24 | ✅ |
| 03 | [Listas, dicionários e textos](estudo-python-nilo-coutinho/mundo-03-listas-dicionarios-e-textos) | 16 | ✅ |
| 04 | [Funções](estudo-python-nilo-coutinho/mundo-04-funcoes) | 10 | 🟡 em andamento |

<details>
<summary><b>Ver os próximos 15 mundos</b></summary>
<br>

| Mundo | Assunto | Fonte |
| :---: | --- | --- |
| 05 | [Arquivos](estudo-python-nilo-coutinho/mundo-05-arquivos) | Nilo, cap. 9 |
| 06 | [Objetos](estudo-python-nilo-coutinho/mundo-06-objetos) | Nilo, cap. 10 |
| 07 | [Banco de dados com SQLite](estudo-python-nilo-coutinho/mundo-07-banco-de-dados-com-sqlite) | Nilo, cap. 11 |
| 08 | [Git e GitHub](estudo-python-nilo-coutinho/mundo-08-git-e-github) | Pro Git |
| 09 | [SQL a fundo](estudo-python-nilo-coutinho/mundo-09-sql-a-fundo) | Nield |
| 10 | [Modelagem de dados](estudo-python-nilo-coutinho/mundo-10-modelagem-de-dados) | Heuser |
| 11 | [Python intermediário](estudo-python-nilo-coutinho/mundo-11-python-intermediario) | Python Fluente |
| 12 | [APIs com FastAPI](estudo-python-nilo-coutinho/mundo-12-apis-com-fastapi) | FastAPI do Zero, aulas 1 a 5 |
| 13 | [Login e projeto completo](estudo-python-nilo-coutinho/mundo-13-login-e-projeto-completo) | FastAPI do Zero, aulas 6 a 10 |
| 14 | [Docker e testes automáticos](estudo-python-nilo-coutinho/mundo-14-docker-e-testes-automaticos) | FastAPI do Zero, aulas 11 e 12 |
| 15 | [Flask](estudo-python-nilo-coutinho/mundo-15-flask) | Flask de A a Z |
| 16 | [AWS e alarmes](estudo-python-nilo-coutinho/mundo-16-aws-e-alarmes) | Cloud Practitioner e documentação da AWS |
| 17 | [Código limpo e code review](estudo-python-nilo-coutinho/mundo-17-codigo-limpo-e-code-review) | Código Limpo |
| 18 | [Padrões de projeto](estudo-python-nilo-coutinho/mundo-18-padroes-de-projeto) | Refactoring.Guru |
| 19 | [Reta final](estudo-python-nilo-coutinho/mundo-19-reta-final) | Guia do Scrum e simulações |

</details>
<!-- /auto:jornada -->

<!-- auto:mentoria -->
**Mentoria com o Antônio:** 61 exercícios em 6 módulos (6 concluídos). Módulo mais recente: [06 · Laços de repetição: `for`, `while` e laços aninhados](estudo-ac/exercicios/modulo-06) ✅
<!-- /auto:mentoria -->

## 🎮 Como eu estudo

- **Uma fonte por assunto.** Cada mundo tem um livro ou curso principal, e eu só passo pro próximo depois de fechar o chefão.
- **Enunciado no topo.** Todo exercício começa com o enunciado num comentário, pra eu (e quem for ler) saber o que o código resolve sem abrir o livro.
- **Missões com cara de trabalho de verdade.** Os subchefões e chefões se passam num estúdio de animação fictício, o *Estúdio Quadro a Quadro*: calculadora de frames, orçamentador, fila de render, catálogo de renders. Os chefões mais pra frente viram projetos que dá pra mostrar.
- **Mentoria semanal com o [Antônio Carlos](https://github.com/acnaweb).** Toda terça a gente revisa o que eu fiz na semana, ele me passa exercícios e desafios novos e me orienta na carreira. Boa parte do ritmo e da direção deste estudo vem dessas conversas.
- **IA como comparação, não como atalho.** Primeiro eu faço do meu jeito. Quando uso IA, a versão dela fica ao lado da minha com o sufixo `_IA`, pra comparar as duas soluções.

## 🙏 Agradecimento

Ao [**Antônio Carlos**](https://github.com/acnaweb) ([@acnaweb](https://github.com/acnaweb)), pelo acompanhamento nessa transição, pela paciência, pelos exercícios bem escolhidos e conselhos de carreira que eu não encontraria em livro nenhum.

## 🗂️ Estrutura

```text
estudo-python/
├── estudo-python-nilo-coutinho/      roteiro principal
│   ├── mundo-04-funcoes/
│   │   ├── cap-08/                   exercícios do capítulo 8 do livro
│   │   ├── subchefoes/               as 3 missões bônus
│   │   └── chefao-orcamentador-2-0/  o projeto de fechamento
│   ├── ...                           um mundo por pasta, do 00 ao 19
│   └── catalogo.json                 mapa de todos os exercícios
├── estudo-ac/
│   └── exercicios/
│       ├── modulo-01/                uma pasta por módulo
│       └── ...
├── ferramentas/
│   └── atualizar_progresso.py        atualiza o progresso dos READMEs
├── progresso.toml                    mundo atual e módulos da mentoria
└── progresso.json                    números do estudo, gerados pelo robô
```

**Nomes dos arquivos:** `5_02.py` é o exercício 5.2. O zero na frente deixa a lista na ordem certa (o `5_02` vem antes do `5_10`). Os programas digitados do livro começam com `programa_`, como `programa_6_07.py`.

## ▶️ Como rodar

Com o Python 3 instalado, na raiz do repositório:

```bash
python estudo-python-nilo-coutinho/mundo-02-decisoes-e-repeticoes/cap-05/5_22.py
```

Os exercícios usam só a biblioteca padrão do Python, então não precisa instalar nada.

## 🔭 Próximos passos

- [ ] Fechar o Mundo 4 (Funções) e o chefão Orçamentador 2.0
- [ ] Mundos 5 a 7: arquivos, objetos e o primeiro banco de dados
- [ ] Uma interface pra navegar pelos exercícios, com cara de TV de tubo dos anos 90 (o `catalogo.json` já prepara isso)

## 🧰 Ferramentas

<p>
  <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/VS_Code-007ACC?style=flat-square&logo=visualstudiocode&logoColor=white" alt="VS Code">
  <img src="https://img.shields.io/badge/Git-F05032?style=flat-square&logo=git&logoColor=white" alt="Git">
  <img src="https://img.shields.io/badge/GitHub-181717?style=flat-square&logo=github&logoColor=white" alt="GitHub">
</p>

---

<p align="center">
  Feito quadro a quadro por <a href="https://github.com/felipenanidev">Felipe Nani</a> ·
  <a href="https://www.linkedin.com/in/felipe-nani-dev/">LinkedIn</a>
</p>
