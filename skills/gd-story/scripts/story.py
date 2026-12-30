#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Confere as tabelas de docs/design/story/story.md: cenas, personagens e promessas.

  uv run story.py check --root .            aponta cena que não muda nada, "e então", personagem solto, promessa não paga
  uv run story.py check --file story.md     o mesmo, em um arquivo solto
  uv run story.py episode E1 --title "A chegada" --root .
                                            cria episodes/E1/. As cenas que estavam soltas em story/ passam para ele

História longa se divide em episodes/ID/, cada um com episode.md, scenes/, storyboards/ e lines.csv. O check junta todos.
A ordem é a da tabela. Se o jogador escolhe, a coluna After diz o que vem antes de cada um: "E1, E2" são os dois, "E2 or E3" é qualquer um, vazio abre a história.

Confere se a história está inteira e coerente no papel. Não diz se ela é boa. Só usa a biblioteca padrão.
"""
import argparse
import pathlib
import re
import sys

LIGACOES = {"start", "therefore", "but", "meanwhile"}
TIPOS = {"setup", "question", "twist"}
PISTAS = 3  # o jogador pula, esquece ou entende errado: menos que isso e a virada parece trapaça
# Os nomes e lugares que se repetem nas histórias de IA, medidos em 2026
BATIDOS = re.compile(r"\b(Elias|Elara|Mara|lighthouse|clockmaker|farol|faroleir[oa]|relojoeir[oa])\b", re.I)


def pasta(raiz):
    """docs/design/story/. Projeto de antes da 1.5.0 tem os arquivos soltos em docs/design/."""
    d = pathlib.Path(raiz) / "docs/design"
    return d if (d / "story.md").exists() and not (d / "story/story.md").exists() else d / "story"


def tabela(texto, primeira):
    """As linhas da tabela cuja primeira coluna tem este nome, cada uma como dicionário."""
    linhas, titulos = [], None
    for x in [*texto.splitlines(), ""]:
        if not x.lstrip().startswith("|"):
            if titulos:
                break
            continue
        partes = [p.strip() for p in x.strip().strip("|").split("|")]
        if not titulos:
            titulos = [p.lower() for p in partes] if partes[0].lower() == primeira else None
        elif not re.fullmatch(r"[:\- ]+", partes[0] or "-"):
            linhas.append(dict(zip(titulos, partes + [""] * len(titulos))))
    return linhas


def lista(t):
    return [x.strip() for x in re.split(r"[,;]", t or "") if x.strip(" -—")]


def ler(caminho):
    try:
        t = pathlib.Path(caminho).read_text(encoding="utf-8-sig")
    except OSError as e:
        sys.exit(f"Erro: não consegui ler {caminho} ({type(e).__name__}).")
    return {"texto": t, "personagens": tabela(t, "character"), "cenas": tabela(t, "scene"), "promessas": tabela(t, "promise")}


def episodios(d, texto):
    """[(id, pasta)] na ordem da tabela 'Episode' de story.md. A pasta pode ainda não existir: episódio só planejado."""
    ids = [x["episode"].strip("* ") for x in tabela(texto, "episode")]
    ids += sorted(p.name for p in (d / "episodes").glob("*/") if p.name not in ids) if (d / "episodes").is_dir() else []
    return [(x, d / "episodes" / x) for x in ids]


def juntar(raiz):
    """story.md com as cenas, promessas e personagens de cada episódio, na ordem da história."""
    d = pasta(raiz)
    h = ler(d / "story.md")
    h |= {"pasta": d, "episodios": [], "de": {c["scene"]: d for c in h["cenas"]}, "soltos": []}
    linhas = tabela(h["texto"], "episode")
    na_tabela = {x["episode"].strip("* ") for x in linhas}
    h["livre"] = any("after" in x for x in linhas)
    depois = {x["episode"].strip("* "): [re.split(r"\s+(?:or|ou)\s+", g) for g in lista(x.get("after"))] for x in linhas}
    for n, p in episodios(d, h["texto"]):
        x = ler(p / "episode.md") if (p / "episode.md").exists() else {"texto": "", "personagens": [], "cenas": [], "promessas": []}
        h["episodios"].append((n, [c["scene"] for c in x["cenas"]]))
        h["de"] |= {c["scene"]: p for c in x["cenas"]}
        for k in ("personagens", "cenas", "promessas"):
            h[k] = h[k] + x[k]
        h["texto"] += "\n\n" + x["texto"]
        if n not in na_tabela and x["texto"]:
            h["soltos"].append(f"episodes/{n} não está na tabela 'Episode' de story.md: não dá para saber a ordem")
        h["soltos"] += [f"{c['scene']}: em episodes/{n}, a cena se chama {n}-S1, {n}-S2..." for c in x["cenas"] if not c["scene"].startswith(f"{n}-")]
    h["soltos"] += [f"o id de episódio '{n}' precisa ser em maiúsculas, sem espaço nem hífen, como E1" for n in na_tabela if not re.fullmatch(r"[A-Z][A-Z0-9]*", n)]
    h["notas"] = [n for n, p in episodios(d, ler(d / "story.md")["texto"]) if n not in na_tabela and not (p / "episode.md").exists()] if na_tabela else []
    ids = [n for n, _ in h["episodios"]]
    fila = {n: [[ids[i - 1]]] if i else [] for i, n in enumerate(ids)}
    if h["livre"]:
        h["soltos"] += [f"{n}: em After, não existe o episódio {x}" for n, gs in depois.items() for g in gs for x in g if x not in ids]
        depois = {n: [g for g in ([x for x in g if x in ids] for g in depois.get(n, [])) if g] for n in ids}
        if voltas := girando(depois):
            h["soltos"].append(f"em After, um espera pelo outro e nenhum começa: {', '.join(voltas)}")
            depois = fila
    h["depois"] = depois if h["livre"] else fila
    return h


# ---------- o que vem antes do quê

def girando(depois):
    """Os episódios que nunca podem começar, porque esperam uns pelos outros."""
    abertos = set()
    while novos := [n for n in depois if n not in abertos and all(any(x in abertos for x in g) for g in depois[n])]:
        abertos |= set(novos)
    return [n for n in depois if n not in abertos]


def lugar(h, x, fim=False):
    """(episódio, posição). O episódio vazio é a própria story.md, que vem antes de todos. Um episódio inteiro vale do começo, ou até o fim."""
    if "_lugar" not in h:
        h["_lugar"] = {c["scene"]: ("", i) for i, c in enumerate(h["cenas"])}
        for n, cenas in h.get("episodios", []):
            h["_lugar"] |= {s: (n, i) for i, s in enumerate(cenas)}
    if x in h["_lugar"]:
        return h["_lugar"][x]
    return (x, 10**6 if fim else -1) if x in h.get("depois", {}) else None


def certos(h, ep, andando=()):
    """Os episódios que todo jogador já terminou ao começar este."""
    memo = h.setdefault("_certos", {})
    if ep not in memo:
        memo[ep] = set()
        for g in h.get("depois", {}).get(ep, []) if ep not in andando else []:
            memo[ep] |= set.intersection(*(certos(h, x, (*andando, ep)) | {x} for x in g))
    return memo[ep]


def sempre_antes(h, a, b):
    """Em qualquer ordem que o jogador escolha, a cena a acontece antes da b."""
    (ea, pa), (eb, pb) = lugar(h, a), lugar(h, b, fim=True)
    return pa < pb if ea == eb else ea == "" or ea in certos(h, eb)


def pode_antes(h, a, b):
    """Em alguma ordem, a acontece antes de b."""
    (ea, pa), (eb, pb) = lugar(h, a), lugar(h, b, fim=True)
    return pa < pb if ea == eb else ea == "" or (eb != "" and eb not in certos(h, ea))


def menos_visto(h, fontes, alvo):
    """No pior caminho até o alvo, quantas destas cenas o jogador já viu."""
    ep, pos = lugar(h, alvo, fim=True)
    fontes = {f: lugar(h, f) for f in fontes}
    aqui = {f for f, (e, p) in fontes.items() if (e == ep and p < pos) or (e == "" and ep != "")}
    conta, memo = {e for e, _ in fontes.values()} - {"", ep}, {}

    def caminhos(n, andando=()):
        """Os menores conjuntos de episódios, entre os que contam, terminados antes de n."""
        if n in andando:
            return {frozenset()}
        if n not in memo:
            tem = {frozenset()}
            for g in h.get("depois", {}).get(n, []):
                op = {s | ({x} & conta) for x in g for s in caminhos(x, (*andando, n))}
                tem = {a | b for a in tem for b in op}
                tem = {s for s in tem if not any(o < s for o in tem)}
            memo[n] = tem
        return memo[n]
    return min(len(aqui | {f for f, (e, _) in fontes.items() if e in c}) for c in caminhos(ep))


def conferir(h):
    erros, avisos = list(h.get("soltos", [])), []
    if h.get("notas"):
        avisos.append(f"fora da tabela 'Episode' de story.md, só com notas: {', '.join(h['notas'])}. Ponha na ordem da história quando souber")
    nomes = [p["character"] for p in h["personagens"]]
    ordem = [c["scene"] for c in h["cenas"]]
    if not ordem:
        return ["não achei a tabela de cenas, com a primeira coluna 'Scene'"], []
    if not nomes:
        erros.append("não achei a tabela de personagens, com a primeira coluna 'Character'")
    todos = ordem + nomes + [p["promise"] for p in h["promessas"]]
    erros += [f"{x} aparece mais de uma vez" for x in dict.fromkeys(todos) if todos.count(x) > 1]
    for p in h["personagens"]:
        if falta := [k for k in ("wants", "voice") if not p.get(k)]:
            avisos.append(f"{p['character']}: sem {' e '.join(falta)}")
    # Quando o jogador escolhe por onde começar, há mais de uma primeira cena
    aberturas = {cenas[0] for n, cenas in h.get("episodios", []) if cenas and not h["depois"][n]}
    vistos, ids = set(), {p["promise"] for p in h["promessas"]}
    for i, c in enumerate(h["cenas"]):
        s = c["scene"]
        if falta := [k for k in ("who", "wants", "obstacle", "before", "after") if not c.get(k)]:
            erros.append(f"{s}: falta {', '.join(falta)}")
        elif c["before"].casefold() == c["after"].casefold():
            erros.append(f"{s}: nada muda, continua '{c['after']}'. Corte ou junte com outra")
        liga = c.get("link", "").lower()
        if liga not in LIGACOES:
            erros.append(f"{s}: link '{liga}' não vale. Use {', '.join(sorted(LIGACOES))}. Se for 'e então', as cenas só estão em fila")
        elif i == 0 and liga != "start" or liga == "start" and i and s not in aberturas:
            erros.append(f"{s}: só a primeira cena usa 'start'")
        quem = lista(c.get("who"))
        vistos |= set(quem)
        erros += [f"{s}: {q} não está na tabela de personagens" for q in quem if nomes and q not in nomes]
        erros += [f"{s}: a promessa {p} não existe na tabela" for p in lista(c.get("promises")) if p not in ids]
    avisos += [f"{n} não aparece como 'who' em nenhuma cena. Tem função?" for n in nomes if n not in vistos]
    for p in h["promessas"]:
        n, tipo = p["promise"], p.get("kind", "").lower()
        plantada, paga = lista(p.get("planted")), lista(p.get("paid"))
        if tipo not in TIPOS:
            erros.append(f"{n}: kind é {', '.join(sorted(TIPOS))}")
        if soltas := [x for x in plantada + paga if not lugar(h, x)]:
            erros.append(f"{n}: não existe a cena {', '.join(soltas)}")
            continue
        if not plantada:
            erros.append(f"{n}: acontece sem ter sido plantada")
        if not paga:
            erros.append(f"{n}: plantada e nunca paga")
        if plantada and paga:
            visto, y = min((menos_visto(h, set(plantada), y), y) for y in paga)
            pede = PISTAS if tipo == "twist" else 1
            if not any(pode_antes(h, x, y) for x in plantada for y in paga) or (not visto and not h.get("livre")):
                erros.append(f"{n}: paga antes de ser plantada")
            elif not visto:
                erros.append(f"{n}: há um caminho em que o jogador chega a {y} sem ter visto onde foi plantada. Plante também em algo que todos fazem antes")
            elif visto < pede:
                erros.append(f"{n}: a virada tem {visto} pista(s) antes dela" + (f" no caminho mais curto até {y}" if h.get("livre") else "") + f". Ponha pelo menos {PISTAS}, em cenas diferentes")
    if batidos := sorted({m[0] for m in BATIDOS.finditer(h["texto"])}):
        avisos.append(f"nomes ou lugares que quase toda história de IA usa: {', '.join(batidos)}")
    return erros, avisos


MODELO = """---
summary: {titulo}
---
# {id}: {titulo}
**Step:** / **What changes in the campaign:** / **Boss:** / **What the player learns here:**

## Scenes
| Scene | Level | Who | Wants | Obstacle | Before | After | Link | Promises |
|---|---|---|---|---|---|---|---|---|
{cenas}

## Promises
| Promise | Kind | What | Planted | Paid |
|---|---|---|---|---|
{promessas}
"""


def cortar(t, primeira):
    """Tira de story.md a tabela e devolve (texto sem ela, as linhas dela)."""
    linhas = t.splitlines()
    ini = next((i for i, x in enumerate(linhas) if re.match(rf"\| *{primeira} *\|", x, re.I)), None)
    if ini is None:
        return t, ""
    fim = ini
    while fim < len(linhas) and linhas[fim].lstrip().startswith("|"):
        fim += 1
    return "\n".join(linhas[:ini] + linhas[fim:]) + "\n", "\n".join(linhas[ini + 2:fim])


def novo_episodio(raiz, n, titulo):
    if not re.fullmatch(r"[A-Z][A-Z0-9]*", n):
        sys.exit("Erro: o id do episódio é curto, em maiúsculas, como E1 ou CAP2.")
    d = pasta(raiz)
    p, f = d / "episodes" / n, d / "story.md"
    if (p / "episode.md").exists():
        sys.exit(f"Erro: {p / 'episode.md'} já existe.")
    t = ler(f)["texto"]
    t, cenas = cortar(t, "scene")
    promessas = ""
    if cenas:
        t, promessas = cortar(t, "promise")
    renomeia = lambda x: re.sub(r"(?<![\w-])([SP]\d+)(?![\w-])", rf"{n}-\1", x)
    p.mkdir(parents=True, exist_ok=True)
    movidos = []
    if cenas:
        for sub in ("scenes", "storyboards"):
            for x in sorted((d / sub).glob("S*.md")):
                (p / sub).mkdir(exist_ok=True)
                x.rename(p / sub / f"{n}-{x.name}")
                movidos.append(f"{sub}/{x.name}")
            if (d / sub).is_dir() and not any((d / sub).iterdir()):
                (d / sub).rmdir()
        if (d / "lines.csv").exists():
            (d / "lines.csv").rename(p / "lines.csv")  # os ids das falas não mudam: tradução e áudio dependem deles
            q = p / "lines.csv"
            q.write_text(re.sub(r"(?m)^([^,\n]+),(S\d+),", rf"\1,{n}-\2,", q.read_text(encoding="utf-8-sig")), encoding="utf-8", newline="")
            movidos.append("lines.csv")
        for x in d.rglob("*.md"):
            if x != f:
                velho = x.read_text(encoding="utf-8-sig")
                if (novo := renomeia(velho)) != velho:
                    x.write_text(novo, encoding="utf-8", newline="\n")
        t = renomeia(t)
    if not tabela(t, "episode"):
        t = t.rstrip("\n") + "\n\n## Episodes\nOne row per episode, in the order of the story. Its scenes live in `episodes/ID/`. A promise may cite an episode that has no scenes yet.\n\n| Episode | Title | What changes in the story | Status |\n|---|---|---|---|\n"
    if n not in [x["episode"].strip("* ") for x in tabela(t, "episode")]:
        linhas = t.splitlines()
        i = next(i for i, x in enumerate(linhas) if re.match(r"\| *episode *\|", x, re.I))
        while i + 1 < len(linhas) and linhas[i + 1].lstrip().startswith("|"):
            i += 1
        linhas.insert(i + 1, f"| {n} | {titulo} | | draft |")
        t = "\n".join(linhas) + "\n"
    f.write_text(t, encoding="utf-8", newline="\n")
    (p / "episode.md").write_text(re.sub(r"\n{3,}", "\n\n", MODELO.format(id=n, titulo=titulo, cenas=renomeia(cenas), promessas=renomeia(promessas))), encoding="utf-8", newline="\n")
    print(f"Criado {p / 'episode.md'}" + (f", com {len(cenas.splitlines())} cena(s) e {', '.join(movidos) or 'nenhum roteiro'}. S1 agora é {n}-S1. Reveja os títulos que ficaram vazios em story.md" if cenas else ""))


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    acoes = p.add_subparsers(dest="acao", required=True)
    s, ep = acoes.add_parser("check"), acoes.add_parser("episode")
    ep.add_argument("id")
    ep.add_argument("--title", dest="titulo", default="")
    ep.add_argument("--root", dest="raiz", default=".")
    s.add_argument("--root", dest="raiz", default=".")
    s.add_argument("--file", dest="arquivo", help="em vez de docs/design/story/story.md")
    a = p.parse_args()
    if a.acao == "episode":
        return novo_episodio(a.raiz, a.id, a.titulo or a.id)
    h = ler(a.arquivo) if a.arquivo else juntar(a.raiz)
    erros, avisos = conferir(h)
    for x in erros:
        print(f"Erro: {x}")
    for x in avisos:
        print(f"Aviso: {x}")
    if erros:
        sys.exit(1)
    print(f"Tabelas certas: {len(h['cenas'])} cena(s), {len(h['personagens'])} personagem(ns), {len(h['promessas'])} promessa(s)" + (f", {len(h['episodios'])} episódio(s)" if h.get("episodios") else "") + ". Se é boa, só lendo e testando.")


if __name__ == "__main__":
    for x in (sys.stdout, sys.stderr):
        x.reconfigure(encoding="utf-8")
    main()
