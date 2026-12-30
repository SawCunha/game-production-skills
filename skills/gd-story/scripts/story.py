#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Confere as tabelas de docs/design/story/story.md: cenas, personagens e promessas.

  uv run story.py check --root .            aponta cena que não muda nada, "e então", personagem solto, promessa não paga
  uv run story.py check --file story.md     o mesmo, em um arquivo solto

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


def conferir(h):
    erros, avisos = [], []
    nomes = [p["character"] for p in h["personagens"]]
    ordem = [c["scene"] for c in h["cenas"]]
    if not ordem:
        return ["não achei a tabela de cenas, com a primeira coluna 'Scene'"], []
    if not nomes:
        erros.append("não achei a tabela de personagens, com a primeira coluna 'Character'")
    erros += [f"{x} aparece mais de uma vez" for x in dict.fromkeys(ordem + nomes) if (ordem + nomes).count(x) > 1]
    for p in h["personagens"]:
        if falta := [k for k in ("wants", "voice") if not p.get(k)]:
            avisos.append(f"{p['character']}: sem {' e '.join(falta)}")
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
        elif (liga == "start") != (i == 0):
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
        if soltas := [x for x in plantada + paga if x not in ordem]:
            erros.append(f"{n}: não existe a cena {', '.join(soltas)}")
            continue
        if not plantada:
            erros.append(f"{n}: acontece sem ter sido plantada")
        if not paga:
            erros.append(f"{n}: plantada e nunca paga")
        if plantada and paga:
            antes = {x for x in plantada if ordem.index(x) < min(ordem.index(y) for y in paga)}
            if not antes:
                erros.append(f"{n}: paga antes de ser plantada")
            elif tipo == "twist" and len(antes) < PISTAS:
                erros.append(f"{n}: a virada tem {len(antes)} pista(s) antes dela. Ponha pelo menos {PISTAS}, em cenas diferentes")
    if batidos := sorted({m[0] for m in BATIDOS.finditer(h["texto"])}):
        avisos.append(f"nomes ou lugares que quase toda história de IA usa: {', '.join(batidos)}")
    return erros, avisos


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="acao", required=True).add_parser("check")
    s.add_argument("--root", dest="raiz", default=".")
    s.add_argument("--file", dest="arquivo", help="em vez de docs/design/story/story.md")
    a = p.parse_args()
    h = ler(a.arquivo or pasta(a.raiz) / "story.md")
    erros, avisos = conferir(h)
    for x in erros:
        print(f"Erro: {x}")
    for x in avisos:
        print(f"Aviso: {x}")
    if erros:
        sys.exit(1)
    print(f"Tabelas certas: {len(h['cenas'])} cena(s), {len(h['personagens'])} personagem(ns), {len(h['promessas'])} promessa(s). Se é boa, só lendo e testando.")


if __name__ == "__main__":
    for x in (sys.stdout, sys.stderr):
        x.reconfigure(encoding="utf-8")
    main()
