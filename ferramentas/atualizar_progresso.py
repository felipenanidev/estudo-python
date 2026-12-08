"""Atualiza o progresso do estudo nos READMEs e no progresso.json.

Roda sozinho no GitHub a cada push (.github/workflows/progresso.yml),
mas também dá pra rodar no computador, na raiz do repositório:

    python ferramentas/atualizar_progresso.py

O que ele faz:
1. Lê o progresso.toml (mundo atual e módulos da mentoria).
2. Conta os exercícios que estão nas pastas.
3. Reescreve só os trechos marcados com <!-- auto:... --> nos READMEs.
4. Gera o progresso.json, que o painel de estudos usa.

Só usa a biblioteca padrão do Python (precisa do Python 3.11 ou mais novo,
por causa do tomllib).
"""

import json
import re
import subprocess
import sys
import tomllib
from pathlib import Path
from urllib.parse import quote

RAIZ = Path(__file__).resolve().parent.parent
PASTA_NILO = RAIZ / "estudo-python-nilo-coutinho"
PASTA_MENTORIA = RAIZ / "estudo-ac" / "exercicios"

# Exercício do livro: 5_02.py, 8_Extra1.py (não conta programa_, _IA nem teste.py)
PADRAO_LIVRO = re.compile(r"^\d+_(\d+|extra\d*)\.py$", re.IGNORECASE)
# Exercício da mentoria: 6_11.py
PADRAO_MENTORIA = re.compile(r"^\d+_\d+\.py$")

TOTAL_MUNDOS = 20


# ---------------------------------------------------------------------------
# 1. Ler o que está no repositório
# ---------------------------------------------------------------------------

def ler_config():
    with open(RAIZ / "progresso.toml", "rb") as arquivo:
        return tomllib.load(arquivo)


def data_do_ultimo_commit(caminho):
    """Data (AAAA-MM-DD) do último commit que mexeu nesse caminho, ou None."""
    try:
        resultado = subprocess.run(
            ["git", "log", "-1", "--format=%cs", "--", str(caminho)],
            cwd=RAIZ, capture_output=True, text=True, check=True,
        )
    except (OSError, subprocess.CalledProcessError):
        return None
    return resultado.stdout.strip() or None


def pasta_do_mundo(numero):
    encontradas = sorted(PASTA_NILO.glob(f"mundo-{numero:02d}-*"))
    return encontradas[0] if encontradas else None


def contar_exercicios_do_mundo(pasta):
    if pasta is None:
        return 0
    return sum(
        1
        for arquivo in pasta.glob("cap-*/*.py")
        if PADRAO_LIVRO.match(arquivo.name)
    )


def montar_mundos(config):
    atual = config["mundo_atual"]
    mundos = []
    for mundo in config["mundos"]:
        numero = mundo["numero"]
        if numero < atual:
            situacao = "concluido"
        elif numero == atual:
            situacao = "em andamento"
        else:
            situacao = "a comecar"
        pasta = pasta_do_mundo(numero)
        mundos.append({
            "numero": numero,
            "nome": mundo["nome"],
            "fonte": mundo["fonte"],
            "pasta": pasta.name if pasta else None,
            "situacao": situacao,
            "exercicios": contar_exercicios_do_mundo(pasta),
        })
    return mundos


def montar_mentoria(config):
    combinados = {item["modulo"]: item for item in config.get("mentoria", [])}
    modulos = []
    for pasta in sorted(PASTA_MENTORIA.glob("modulo-*")):
        numero = int(pasta.name.split("-")[1])
        arquivos = sorted(a.name for a in pasta.glob("*.py") if PADRAO_MENTORIA.match(a.name))
        combinado = combinados.get(numero, {})
        total = combinado.get("total")
        feitos = len(arquivos)
        modulos.append({
            "modulo": numero,
            "pasta": pasta.name,
            "assunto": combinado.get("assunto", "a definir"),
            "feitos": feitos,
            "total": total,
            "concluido": total is not None and feitos >= total,
            "primeiro": arquivos[0][:-3] if arquivos else None,
            "ultimo": arquivos[-1][:-3] if arquivos else None,
            "ultima_entrega": data_do_ultimo_commit(pasta.relative_to(RAIZ)),
        })
    return modulos


# ---------------------------------------------------------------------------
# 2. Montar os textos
# ---------------------------------------------------------------------------

def badge(rotulo, texto, cor, extra=""):
    def limpar(valor):
        return quote(valor.replace("-", "--").replace(" ", "_"), safe="_")
    return (
        f'  <img src="https://img.shields.io/badge/{limpar(rotulo)}-{limpar(texto)}-{cor}'
        f'?style=for-the-badge{extra}" alt="{rotulo}: {texto}">'
    )


def bloco_badges(mundos, mentoria, atual):
    mundo_atual = next(m for m in mundos if m["numero"] == atual)
    total_mentoria = sum(m["feitos"] for m in mentoria)
    linhas = [
        '<p align="center">',
        '  <img src="https://img.shields.io/badge/Python-3-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python 3">',
        badge("progresso", f"{atual}/{TOTAL_MUNDOS} mundos", "2EA043"),
        badge("mundo atual", f"{atual:02d} · {mundo_atual['nome']}", "FFD43B", "&labelColor=30363D"),
        badge("mentoria", f"{total_mentoria} exercícios", "1F6FEB"),
        '  <img src="https://img.shields.io/badge/objetivo-back--end_Python-8957E5?style=for-the-badge" alt="Objetivo: back-end Python">',
        "</p>",
    ]
    return "\n".join(linhas)


def icone(situacao):
    return {"concluido": "✅", "em andamento": "🟡 em andamento", "a comecar": "⬜"}[situacao]


def link_mundo(mundo):
    if mundo["pasta"] is None:
        return mundo["nome"]
    return f"[{mundo['nome']}](estudo-python-nilo-coutinho/{mundo['pasta']})"


def bloco_jornada(mundos, atual):
    # Mapa da jornada (os mundos agrupados em etapas)
    etapas = [
        ("A", '"🐍 Base de Python<br/>mundos 0 a 7"', range(0, 8)),
        ("B", '"🛠️ Ferramentas<br/>Git, SQL e modelagem<br/>mundos 8 a 10"', range(8, 11)),
        ("C", '"⚙️ Python intermediário<br/>mundo 11"', range(11, 12)),
        ("D", '"🌐 APIs e web<br/>FastAPI e Flask<br/>mundos 12 a 15"', range(12, 16)),
        ("E", '"☁️ Nuvem e qualidade<br/>AWS, código limpo, padrões<br/>mundos 16 a 18"', range(16, 19)),
        ("F", '"🏁 Reta final<br/>mundo 19"', range(19, 20)),
    ]
    grupos = {"feito": [], "atual": [], "proximo": []}
    for letra, _, faixa in etapas:
        if atual > faixa[-1]:
            grupos["feito"].append(letra)
        elif atual in faixa:
            grupos["atual"].append(letra)
        else:
            grupos["proximo"].append(letra)

    mapa = ["```mermaid", "flowchart LR"]
    for letra, texto, _ in etapas:
        mapa.append(f"    {letra}[{texto}]")
    mapa.append("    " + " --> ".join(letra for letra, _, _ in etapas))
    mapa += [
        "",
        "    classDef feito fill:#2EA043,stroke:#1A7F37,color:#ffffff",
        "    classDef atual fill:#FFD43B,stroke:#B8860B,color:#1a1a1a",
        "    classDef proximo fill:#21262D,stroke:#484F58,color:#C9D1D9",
    ]
    for classe, letras in grupos.items():
        if letras:
            mapa.append(f"    class {','.join(letras)} {classe}")
    mapa.append("```")

    barra = "".join(
        "🟩" if m["situacao"] == "concluido" else "🟨" if m["situacao"] == "em andamento" else "⬜"
        for m in mundos
    )

    feitos = [m for m in mundos if m["numero"] <= atual]
    proximos = [m for m in mundos if m["numero"] > atual]

    tabela = [
        "| Mundo | Assunto | Exercícios | Situação |",
        "| :---: | --- | :---: | :---: |",
    ]
    for m in feitos:
        exercicios = m["exercicios"] or "—"
        tabela.append(f"| {m['numero']:02d} | {link_mundo(m)} | {exercicios} | {icone(m['situacao'])} |")

    partes = mapa + ["", f"**Progresso:** {barra}", ""] + tabela
    if proximos:
        partes += [
            "",
            "<details>",
            f"<summary><b>Ver os próximos {len(proximos)} mundos</b></summary>",
            "<br>",
            "",
            "| Mundo | Assunto | Fonte |",
            "| :---: | --- | --- |",
        ]
        for m in proximos:
            partes.append(f"| {m['numero']:02d} | {link_mundo(m)} | {m['fonte']} |")
        partes += ["", "</details>"]
    return "\n".join(partes)


def bloco_mentoria_resumo(mentoria):
    if not mentoria:
        return "_Ainda sem exercícios da mentoria._"
    total = sum(m["feitos"] for m in mentoria)
    concluidos = sum(1 for m in mentoria if m["concluido"])
    ultimo = mentoria[-1]
    situacao = "✅" if ultimo["concluido"] else "🟡 em andamento"
    return (
        f"**Mentoria com o Antônio:** {total} exercícios em {len(mentoria)} módulos "
        f"({concluidos} concluídos). Módulo mais recente: "
        f"[{ultimo['modulo']:02d} · {ultimo['assunto']}](estudo-ac/exercicios/{ultimo['pasta']}) {situacao}"
    )


def faixa_de_exercicios(modulo):
    if modulo["feitos"] == 0:
        return "—"
    primeiro = modulo["primeiro"].replace("_", ".")
    ultimo = modulo["ultimo"].replace("_", ".")
    return primeiro if primeiro == ultimo else f"{primeiro} a {ultimo}"


def bloco_tabela_mentoria(mentoria):
    linhas = [
        "| Módulo | Assunto | Exercícios | Situação |",
        "| :---: | --- | :---: | :---: |",
    ]
    for m in mentoria:
        if m["concluido"]:
            situacao = "✅"
        elif m["total"]:
            situacao = f"🟡 {m['feitos']}/{m['total']}"
        else:
            situacao = f"🟡 {m['feitos']} até agora"
        linhas.append(
            f"| [{m['modulo']:02d}](exercicios/{m['pasta']}) | {m['assunto']} "
            f"| {faixa_de_exercicios(m)} | {situacao} |"
        )
    return "\n".join(linhas)


def bloco_tabela_nilo(mundos):
    nomes = {"concluido": "concluído", "em andamento": "em andamento", "a comecar": "a começar"}
    linhas = ["| Mundo | Fonte | Situação |", "| --- | --- | --- |"]
    for m in mundos:
        nome = f"{m['numero']} · {m['nome']}"
        link = f"[{nome}]({m['pasta']})" if m["pasta"] else nome
        linhas.append(f"| {link} | {m['fonte']} | {nomes[m['situacao']]} |")
    return "\n".join(linhas)


# ---------------------------------------------------------------------------
# 3. Escrever nos arquivos
# ---------------------------------------------------------------------------

def trocar_bloco(texto, nome, conteudo, arquivo):
    """Troca o que está entre <!-- auto:nome --> e <!-- /auto:nome -->."""
    inicio = f"<!-- auto:{nome} -->"
    fim = f"<!-- /auto:{nome} -->"
    padrao = re.compile(re.escape(inicio) + r".*?" + re.escape(fim), re.DOTALL)
    if not padrao.search(texto):
        sys.exit(f"Erro: não achei as marcações {inicio} e {fim} em {arquivo}.")
    return padrao.sub(lambda _: f"{inicio}\n{conteudo}\n{fim}", texto, count=1)


def atualizar_arquivo(caminho, blocos):
    texto_antigo = caminho.read_text(encoding="utf-8")
    texto_novo = texto_antigo
    for nome, conteudo in blocos.items():
        texto_novo = trocar_bloco(texto_novo, nome, conteudo, caminho.relative_to(RAIZ))
    if texto_novo != texto_antigo:
        caminho.write_text(texto_novo, encoding="utf-8", newline="\n")
        print(f"Atualizado: {caminho.relative_to(RAIZ)}")
    else:
        print(f"Sem mudança: {caminho.relative_to(RAIZ)}")


def main():
    config = ler_config()
    atual = config["mundo_atual"]
    mundos = montar_mundos(config)
    mentoria = montar_mentoria(config)

    atualizar_arquivo(RAIZ / "README.md", {
        "badges": bloco_badges(mundos, mentoria, atual),
        "jornada": bloco_jornada(mundos, atual),
        "mentoria": bloco_mentoria_resumo(mentoria),
    })
    atualizar_arquivo(RAIZ / "estudo-ac" / "README.md", {
        "modulos": bloco_tabela_mentoria(mentoria),
    })
    atualizar_arquivo(PASTA_NILO / "README.md", {
        "mundos": bloco_tabela_nilo(mundos),
    })

    datas = [m["ultima_entrega"] for m in mentoria if m["ultima_entrega"]]
    progresso = {
        "mundo_atual": atual,
        "mundos_concluidos": atual,
        "total_mundos": TOTAL_MUNDOS,
        "exercicios_do_livro": sum(m["exercicios"] for m in mundos),
        "mundos": mundos,
        "mentoria": {
            "total_exercicios": sum(m["feitos"] for m in mentoria),
            "modulos_concluidos": sum(1 for m in mentoria if m["concluido"]),
            "ultima_entrega": max(datas) if datas else None,
            "modulos": mentoria,
        },
    }
    caminho_json = RAIZ / "progresso.json"
    novo_json = json.dumps(progresso, ensure_ascii=False, indent=2) + "\n"
    antigo_json = caminho_json.read_text(encoding="utf-8") if caminho_json.exists() else ""
    if novo_json != antigo_json:
        caminho_json.write_text(novo_json, encoding="utf-8", newline="\n")
        print("Atualizado: progresso.json")
    else:
        print("Sem mudança: progresso.json")


if __name__ == "__main__":
    main()
