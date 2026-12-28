#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Acha a skill certa sem gastar contexto: lê os cabeçalhos no disco e imprime poucas linhas.

  uv run rota.py buscar "salvar progresso" --engine unity [--n 3]
  uv run rota.py instalar unity|unreal [--simular]
  uv run rota.py atualizar
  uv run rota.py listar

A biblioteca é a do projeto (.skills-jogo/biblioteca) ou, se não houver, a pessoal (~/.skills-jogo/biblioteca).
"""
import argparse
import csv
import json
import math
import os
import pathlib
import re
import shutil
import subprocess
import sys
import unicodedata

CASA = pathlib.Path.home()
PASTA = pathlib.Path(__file__).resolve().parents[1]


def achar_biblioteca():
    """Variável de ambiente, depois a do projeto (subindo da pasta atual e do script), depois a pessoal."""
    if os.environ.get("SKILLS_JOGO_BIBLIOTECA"):
        return pathlib.Path(os.environ["SKILLS_JOGO_BIBLIOTECA"])
    for inicio in (pathlib.Path.cwd(), PASTA):
        for p in (inicio, *inicio.parents):
            if (p / ".skills-jogo" / "biblioteca").is_dir():
                return p / ".skills-jogo" / "biblioteca"
    return CASA / ".skills-jogo" / "biblioteca"


BIB = achar_biblioteca()
REPOS = json.loads((PASTA / "references" / "repositorios.json").read_text(encoding="utf-8"))
AVISOS = {n: t for r in REPOS.values() for n, t in r.get("avisos", {}).items()}
CONDUTORAS = {"router", "game-loop", "using-unity", "unreal-skill", "create-toolset", "ue-project-context"}
VAZIAS = set("a o e de da do das dos em no na para por com um uma que the and for use when not or in to of on is meu minha quero fazer criar cria faz jogo".split())
OUTRAS = ("godot", "roblox", "phaser", "pixijs", "threejs", "bevy", "defold", "love2d", "pygame", "ebitengine")


def palavras(texto):
    t = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode().lower()
    return [p for p in re.findall(r"[a-z0-9]+", t) if p not in VAZIAS and len(p) > 1]


def parecidas(a, b):
    return a == b or (min(len(a), len(b)) >= 5 and a[:5] == b[:5])


def cabecalho(caminho):
    try:
        with open(caminho, encoding="utf-8", errors="ignore") as f:
            texto = f.read(4000)
    except OSError:
        return None
    m = re.match(r"---\r?\n(.*?)\r?\n---", texto, re.S)
    if not m:
        return None
    bloco = m.group(1)
    nome = re.search(r"^name:\s*(.+)$", bloco, re.M)
    desc = re.search(r"^description:\s*[>|]?-?\s*(.*?)(?=^\S+:|\Z)", bloco, re.M | re.S)
    if not nome or not desc:
        return None
    return nome.group(1).strip("\"' "), " ".join(desc.group(1).split()).strip("\"'")


def coletar(raiz):
    """Devolve {nome: item}. Instalada vence biblioteca; a primeira achada vence repetida."""
    achadas = {}

    def por(caminho, modo, prefixo=""):
        c = cabecalho(caminho)
        if not c or c[0] in CONDUTORAS or c[0] in achadas:
            return
        achadas[c[0]] = {"nome": c[0], "desc": c[1], "arquivo": caminho, "modo": modo, "chamada": prefixo + c[0]}

    for base in (raiz / ".claude" / "skills", CASA / ".claude" / "skills", raiz / ".agents" / "skills", CASA / ".agents" / "skills"):
        for f in sorted(base.glob("*/SKILL.md")):
            por(f, "chamar")
    propria = pathlib.Path(__file__).resolve().parents[2]
    for f in sorted([*propria.glob("*/SKILL.md"), *propria.glob("*/GUIA.md")]):
        por(f, "ler")
    for f in sorted((CASA / ".claude" / "plugins" / "cache").glob("*/*/*/skills/*/SKILL.md")):
        por(f, "chamar", f.parts[-5] + ":")
    for f in sorted((CASA / ".claude" / "plugins" / "cache").glob("*/*/*/skills/using-unity/references/*/*.md")):
        if f.stem == f.parent.name:
            por(f, "ler")
    if BIB.is_dir():
        for repo in sorted(p for p in BIB.iterdir() if p.is_dir() and not p.name.startswith(".")):
            so = set(REPOS.get(repo.name, {}).get("so", []))
            for f in sorted(repo.rglob("SKILL.md")):
                if not so or f.parent.name in so:
                    por(f, "ler")
        for f in sorted(BIB.glob("*/skills/using-unity/references/*/*.md")):
            if f.stem == f.parent.name:
                por(f, "ler")
    return achadas


def serve(nome, engine):
    if nome.startswith(OUTRAS):
        return False
    if engine == "unity":
        return not nome.startswith(("ue-", "cpp-")) and "unreal" not in nome and not nome.endswith("-cpp")
    if engine == "unreal":
        return "unity" not in nome and "csharp" not in nome
    return True


def buscar(a):
    itens = {n: i for n, i in coletar(pathlib.Path(a.raiz)).items() if serve(n, a.engine)}
    termos = palavras(a.assunto)
    if not termos:
        sys.exit("Erro: diga o assunto em 2 a 4 palavras.")
    if not itens:
        print("Biblioteca vazia. Instale com: uv run rota.py instalar unity (ou unreal)")
        return
    # Skills de nicho (VR, por exemplo) só aparecem quando o assunto cita o nicho
    for repo, r in REPOS.items():
        if r.get("so_com") and not set(r["so_com"]) & set(termos):
            itens = {n: i for n, i in itens.items() if BIB / repo not in i["arquivo"].parents or n == a.assunto.strip()}
    notas = {}
    with open(PASTA / "references" / "rotas.csv", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if r["engine"] not in ("todas", a.engine or r["engine"]):
                continue
            n = sum(any(parecidas(t, p) for p in palavras(r["termos"])) for t in termos)
            if n:
                extra = 0.5 if r["engine"] == a.engine else 0
                notas[r["skill"]] = max(notas.get(r["skill"], 0), 4 * n + extra)
    faltam = sorted((s for s in notas if s not in itens), key=lambda s: -notas[s])
    textos = {n: set(palavras(n + " " + i["desc"].split("Not for")[0].split("Não use")[0])) for n, i in itens.items()}
    for t in termos:
        com = [n for n, ps in textos.items() if any(parecidas(t, p) for p in ps)]
        for n in com:
            notas[n] = notas.get(n, 0) + math.log(1 + len(itens) / len(com)) * (1.6 if t in palavras(n) else 1) * 0.6
    if "-" in a.assunto and a.assunto.strip() in itens:
        notas = {a.assunto.strip(): 1}
        faltam = []
    ordem = sorted((n for n in notas if n in itens), key=lambda n: (-notas[n], n))
    corte = notas[ordem[0]] * 0.45 if ordem else 0
    for n in [x for x in ordem if notas[x] >= corte][: a.n]:
        i = itens[n]
        tam = i["arquivo"].stat().st_size // 3500 + 1
        alvo = i["chamada"] if i["modo"] == "chamar" else i["arquivo"]
        print(f"{i['modo']}  {n}  (~{tam} mil tokens)\n  {i['desc'][:150]}\n  {alvo}")
        if n in AVISOS and BIB in i["arquivo"].parents:
            print(f"  Atenção: {AVISOS[n]}")
    if not ordem:
        print("Nada encontrado. Tente o termo em inglês ou siga sem skill.")
    if faltam and (not ordem or notas[faltam[0]] > notas[ordem[0]]):
        print(f"A indicada seria '{faltam[0]}', que não está instalada. Veja 'instalar'.")


def git(*args):
    r = subprocess.run(["git", *args], capture_output=True, text=True)
    return r.returncode == 0, (r.stdout or r.stderr).strip()


def versao(d):
    return git("-C", str(d), "log", "-1", "--format=%h %cs")[1]


def buscar_commit(d, alvo):
    ok, msg = git("-C", str(d), "fetch", "-q", "--depth", "1", "--filter=blob:none", "origin", alvo)
    return git("-C", str(d), "checkout", "-q", "--detach", "FETCH_HEAD") if ok else (ok, msg)


def instalar(a):
    """Baixa cada repositório na versão conferida (commit fixo), não na mais nova."""
    falhas = 0
    for nome, r in REPOS.items():
        if not set(a.grupos) & set(r["grupos"]) and "comum" not in r["grupos"]:
            continue
        destino = BIB / nome
        if (destino / ".git").exists():
            print(f"  já existe  {nome}  {versao(destino)}")
            continue
        if a.simular:
            print(f"  baixaria   {nome}  {r['url']}  ({r['licenca']})")
            continue
        tmp = BIB / f".{nome}.tmp"
        shutil.rmtree(tmp, ignore_errors=True)
        tmp.mkdir(parents=True)
        ok, msg = git("init", "-q", str(tmp))
        if ok:
            ok, msg = git("-C", str(tmp), "remote", "add", "origin", r["url"])
        if ok and r.get("pastas"):
            ok, msg = git("-C", str(tmp), "sparse-checkout", "set", *r["pastas"])
        if ok:
            ok, msg = buscar_commit(tmp, r["commit"])
        if ok:
            shutil.rmtree(destino, ignore_errors=True)
            tmp.rename(destino)
            print(f"  instalada  {nome}  {versao(destino)}  ({r['licenca']})")
        else:
            falhas += 1
            shutil.rmtree(tmp, ignore_errors=True)
            print(f"  FALHOU     {nome}: {msg[:200]}")
    if falhas:
        sys.exit(1)


def atualizar(_):
    """Vai para a versão mais nova de cada autor. Só quando a pessoa pedir."""
    for d in sorted(p for p in BIB.glob("*") if (p / ".git").exists()):
        antes = versao(d)
        ok, msg = buscar_commit(d, "HEAD")
        print(f"{d.name}: {antes} -> {versao(d)}" if ok else f"{d.name}: FALHOU {msg[:200]}")


def listar(a):
    itens = coletar(pathlib.Path(a.raiz))
    cham = [i for i in itens.values() if i["modo"] == "chamar"]
    print(f"Instaladas (custam em toda conversa): {len(cham)}, cerca de {round(sum(len(i['desc']) + len(i['nome']) for i in cham) / 3.5)} tokens de descrições")
    print(f"Na biblioteca (custo zero até o uso): {len(itens) - len(cham)}")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="acao", required=True)
    b = s.add_parser("buscar")
    b.add_argument("assunto")
    b.add_argument("--engine", choices=["unity", "unreal"])
    b.add_argument("--n", type=int, default=3)
    i = s.add_parser("instalar")
    i.add_argument("grupos", nargs="+", choices=["unity", "unreal"])
    i.add_argument("--simular", action="store_true")
    s.add_parser("atualizar")
    li = s.add_parser("listar")
    for x in (b, li):
        x.add_argument("--raiz", default=".")
    a = p.parse_args()
    {"buscar": buscar, "instalar": instalar, "atualizar": atualizar, "listar": listar}[a.acao](a)


if __name__ == "__main__":
    main()
