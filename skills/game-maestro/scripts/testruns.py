#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Diz quais testes rodar agora e quais pular, para não repetir o que já passou e não mudou.

  uv run testruns.py due --moment wave|task|milestone|release --root .     o que rodar, adiar e pular, com o motivo
  uv run testruns.py record auto-fast pass --seconds 12 --root .           anota o resultado (pass ou fail)

  auto-fast   testes automáticos rápidos       auto-slow   os marcados como Slow
  V3          teste ao vivo do test-plan.md    (o rounds.py result anota sozinho)

Regra: sem mudança nos arquivos do teste desde que passou, pula. Mudou: o rápido roda; o demorado espera
team.slow_tests_days, o fim da entrega ou a publicação. O registro fica nesta máquina, fora do git.
"""
import argparse
import datetime
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

sys.dont_write_bytecode = True
import config  # noqa: E402
import project  # noqa: E402

REGISTRO = ".skills-jogo/evidence/tests.json"
MOMENTOS = ["wave", "task", "milestone", "release"]
AUTO = ["auto-fast", "auto-slow"]
LENTO = 60  # segundos: teste ao vivo que passou disso conta como demorado, mesmo sem estar marcado
# Mudar isto não muda o jogo
FORA = ["docs", ".skills-jogo", ".claude", ".agents", ".opencode", "*.md"]
# Em que tipo de rodada do plano cada momento procura os testes ao vivo
RODADAS = {"wave": [], "task": ["feature"], "milestone": ["feature", "regression"], "release": ["release"]}
DA_RODADA = {"smoke": "task", "feature": "task", "explore": "task", "regression": "milestone", "release": "release"}


def git(raiz, *a, **ambiente):
    try:
        r = subprocess.run(["git", "-c", "core.quotepath=off", *a], cwd=raiz, capture_output=True, text=True, encoding="utf-8", errors="replace", env={**os.environ, **ambiente})
    except OSError:
        return None
    return r.stdout.strip() if r.returncode == 0 else None


def foto(raiz):
    """Um retrato dos arquivos como estão agora, gravados ou não em commit. Usa um índice à parte: o do usuário não muda."""
    indice = git(raiz, "rev-parse", "--git-path", "index")
    if indice is None:
        return ""
    with tempfile.TemporaryDirectory() as t:
        copia = pathlib.Path(t) / "index"
        if (pathlib.Path(raiz) / indice).is_file():
            shutil.copy2(pathlib.Path(raiz) / indice, copia)
        if git(raiz, "add", "-A", "--", ".", GIT_INDEX_FILE=str(copia)) is None:
            return ""
        return git(raiz, "write-tree", GIT_INDEX_FILE=str(copia)) or ""


def mudou(raiz, antes, agora, onde=()):
    """Arquivos do jogo que mudaram entre dois retratos. None quando não dá para saber."""
    if not antes or not agora:
        return None
    if antes == agora:
        return []
    r = git(raiz, "diff", "--name-only", "--relative", antes, agora, "--", *(onde or ["."]), *(f":(exclude,glob)**/{x}" if "*" in x else f":(exclude){x}" for x in FORA))
    return None if r is None else r.splitlines()


def abrir(raiz):
    try:
        d = json.loads((pathlib.Path(raiz) / REGISTRO).read_text(encoding="utf-8"))
        return d if isinstance(d, dict) else {}
    except (OSError, ValueError):
        return {}


def anotar(raiz, ident, resultado, segundos=None, momento=None):
    d = abrir(raiz)
    t = d.setdefault(ident, {})
    t["last"] = resultado
    if segundos:
        t["seconds"] = segundos
    if resultado == "pass":
        t["passed"] = {"tree": foto(raiz), "at": datetime.datetime.now().isoformat(timespec="seconds")}
        if momento == "release":
            t["released"] = t["passed"]["tree"]
    f = pathlib.Path(raiz) / REGISTRO
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(json.dumps(d, indent=1), encoding="utf-8", newline="\n")
    return t


def caminhos(v):
    return [x.strip().strip("`") for x in v.get("cobre", "").split(",") if x.strip().strip("`") not in ("", "-", "all")]


def do_plano(raiz):
    import rounds  # aqui dentro porque o rounds.py também usa este arquivo
    f = project.versao(raiz) / "test-plan.md"
    return rounds.linhas_do_plano(f.read_text(encoding="utf-8-sig")) if f.exists() else []


def tem_lentos(raiz, plano, d):
    return "auto-slow" in d or any(v["tipo"] == "automatic" and v["ritmo"] == "slow" for v in plano) \
        or bool(git(raiz, "grep", "--untracked", "-lE", r'Category\("Slow"\)|"[A-Za-z0-9_.]+\.Slow\.', "--", "*.cs", "*.cpp"))


def decidir(raiz, ident, momento, d, agora, v=None):
    """('run' | 'wait' | 'skip', motivo) para um teste."""
    t, onde = d.get(ident, {}), caminhos(v or {})
    passou = t.get("passed")
    lento = ident == "auto-slow" or bool(v) and (v["ritmo"] == "slow" or v["ritmo"] != "fast" and (t.get("seconds") or 0) > LENTO)
    if momento == "release" and v:
        # O jogo gerado é outro programa: passar no editor não vale por ele
        return ("skip", "já passou no jogo gerado com estes arquivos") if t.get("released") and mudou(raiz, t["released"], agora, onde) == [] else ("run", "antes de publicar")
    if t.get("last") == "fail":
        return "run", "falhou na última vez"
    if not passou:
        return "run", "nunca passou nesta máquina"
    lista = mudou(raiz, passou["tree"], agora, onde)
    if lista == []:
        return "skip", f"passou em {passou['at'][:16].replace('T', ' ')} e nada dele mudou"
    motivo = f"mudou {lista[0]}" + (f" e mais {len(lista) - 1}" if len(lista) > 1 else "") if lista else "não dá para saber o que mudou"
    if not lento or momento in ("milestone", "release"):
        return "run", motivo
    if v and onde and lista and v["risco"] == "high":
        return "run", motivo + ", que este teste de risco alto cobre"
    dias = config.ler(pathlib.Path(raiz))[0]["team.slow_tests_days"]
    vence = datetime.datetime.fromisoformat(passou["at"]) + datetime.timedelta(days=dias)
    if datetime.datetime.now() >= vence:
        return "run", f"{motivo}, e a última vez foi em {passou['at'][:10]}"
    return "wait", f"demorado, {motivo}. Fica para {vence:%d/%m %H:%M}, ou para o fim da entrega"


def lista(raiz, momento):
    d, agora, plano = abrir(raiz), foto(raiz), do_plano(raiz)
    saida = [("auto-fast", "testes automáticos rápidos", *decidir(raiz, "auto-fast", momento, d, agora))]
    if momento != "wave" and tem_lentos(raiz, plano, d):
        saida.append(("auto-slow", "testes automáticos demorados", *decidir(raiz, "auto-slow", momento, d, agora)))
    for v in plano:
        quando = [x.strip() for x in v["quando"].split(",")]
        if v["tipo"] == "live" and set(quando) & set(RODADAS[momento]):
            saida.append((v["teste"], v["o que"], *decidir(raiz, v["teste"], momento, d, agora, v)))
    return saida, d


def mostrar(a):
    raiz = pathlib.Path(a.raiz)
    itens, d = lista(raiz, a.momento)
    for etapa, titulo in (("run", "Rodar agora"), ("wait", "Deixar para depois"), ("skip", "Pular")):
        meus = [i for i in itens if i[2] == etapa]
        if meus:
            tempo = sum(d.get(i[0], {}).get("seconds") or 0 for i in meus)
            print(f"{titulo}" + (f" (cerca de {max(1, round(tempo / 60))} min)" if tempo else "") + ":")
            for i, nome, _, motivo in meus:
                print(f"  {i:<10} {nome}: {motivo}")
    if not [i for i in itens if i[2] == "run"]:
        print("Nada para rodar agora.")
    if not foto(raiz):
        print("Aviso: sem git nesta pasta, não dá para saber o que mudou, e tudo roda sempre.")


def guardar(a):
    raiz = pathlib.Path(a.raiz)
    if a.id not in AUTO and a.id not in {v["teste"] for v in do_plano(raiz)}:
        sys.exit(f"Erro: '{a.id}' não é {', '.join(AUTO)} nem um teste do test-plan.md desta versão.")
    t = anotar(raiz, a.id, a.resultado, a.segundos, a.momento)
    print(f"{a.id}: {a.resultado}")
    if a.id == "auto-fast" and (t.get("seconds") or 0) > LENTO:
        print(f"Aviso: os rápidos levaram {round(t['seconds'])} s. Marque como Slow os que mais demoram, para eles não rodarem a cada onda.")


def main():
    for x in (sys.stdout, sys.stderr):
        x.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="acao", required=True)
    du, re_ = s.add_parser("due"), s.add_parser("record")
    du.add_argument("--moment", dest="momento", choices=MOMENTOS, default="wave")
    re_.add_argument("id")
    re_.add_argument("resultado", choices=["pass", "fail"])
    re_.add_argument("--seconds", dest="segundos", type=float)
    re_.add_argument("--moment", dest="momento", choices=MOMENTOS)
    for x in (du, re_):
        x.add_argument("--root", dest="raiz", default=".")
    a = p.parse_args()
    {"due": mostrar, "record": guardar}[a.acao](a)


if __name__ == "__main__":
    main()
