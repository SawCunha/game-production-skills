#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Analisa um projeto de jogo existente e cria a base de documentos das skills.

  uv run adotar.py analisar --raiz PASTA_DO_JOGO
  uv run adotar.py aplicar  --raiz PASTA_DO_JOGO [--trilha rapida|completa] [--fase construcao]

'analisar' só lê. 'aplicar' escreve apenas em docs/ e CHANGELOG.md e nunca sobrescreve.
"""
import argparse
import datetime
import json
import os
import pathlib
import re
import subprocess
import sys

PULAR = {"Library", "Temp", "Logs", "obj", "Obj", "Build", "Builds", "Binaries", "Intermediate", "Saved",
         "DerivedDataCache", "node_modules", ".git", ".vs", ".idea", "UserSettings", "_bmad", ".claude", ".agents"}
TERCEIROS = {"Plugins", "ThirdParty", "Third Party", "TextMesh Pro", "Samples", "Packages", "PackageCache"}
CODIGO = {".cs", ".cpp", ".h", ".hpp"}
NOTA = re.compile(r"(?://|/\*|#).*?\b(TODO|FIXME|HACK|BUG)\b[:\s]*(.*)")
SALVAR = {"PlayerPrefs": "PlayerPrefs", "persistentDataPath": "arquivo em persistentDataPath", "USaveGame": "SaveGame", "SaveGameToSlot": "SaveGame"}
ESTADOS = {"backlog": "fila", "drafted": "pronta", "ready-for-dev": "pronta", "in-progress": "fazendo", "review": "revisar", "done": "feita"}


def ler(p):
    try:
        return p.read_text(encoding="utf-8-sig", errors="ignore")
    except OSError:
        return ""


def achar_raiz(raiz):
    cand = [raiz, *sorted(p for p in raiz.glob("*") if p.is_dir() and p.name not in PULAR)]
    for c in cand:
        if (c / "ProjectSettings" / "ProjectVersion.txt").exists():
            return c, "unity"
        if list(c.glob("*.uproject")):
            return c, "unreal"
    for c in cand:
        if (c / "project.godot").exists():
            sys.exit("Projeto Godot: este conjunto cobre Unity e Unreal.")
    sys.exit("Não achei projeto Unity (ProjectSettings/ProjectVersion.txt) nem Unreal (*.uproject) nesta pasta ou um nível abaixo.")


def andar(raiz):
    for pasta, dirs, arqs in os.walk(raiz):
        dirs[:] = sorted(d for d in dirs if d not in PULAR and not d.startswith("."))
        for a in arqs:
            yield pathlib.Path(pasta) / a


def git(raiz, *args):
    try:
        r = subprocess.run(["git", "-C", str(raiz), *args], capture_output=True, text=True, timeout=60)
        return r.stdout.strip() if r.returncode == 0 else None
    except (OSError, subprocess.TimeoutExpired):
        return None


def coletar(raiz, engine):
    f = {"engine": engine, "versao": "?", "cenas": [], "pacotes": [], "notas": [], "docs": [], "salvar": set(), "testes": 0,
         "codigo": 0, "linhas": 0, "terceiros": 0, "maiores": [], "pastas": {}, "bmad": None, "cont": {}, "avisos": []}
    if engine == "unity":
        m = re.search(r"m_EditorVersion:\s*(\S+)", ler(raiz / "ProjectSettings" / "ProjectVersion.txt"))
        f["versao"] = m.group(1) if m else "?"
        try:
            deps = json.loads(ler(raiz / "Packages" / "manifest.json") or "{}").get("dependencies", {})
            f["pacotes"] = [f"{k} {v}" for k, v in sorted(deps.items()) if not k.startswith("com.unity.modules")]
        except json.JSONDecodeError:
            f["avisos"].append("Packages/manifest.json não foi lido")
        eb = ler(raiz / "ProjectSettings" / "EditorBuildSettings.asset")
        f["cenas"] = [c.strip() for lig, c in re.findall(r"enabled:\s*(\d)\s*\n\s*path:\s*(.+)", eb) if lig == "1"]
    else:
        up = sorted(raiz.glob("*.uproject"))[0]
        try:
            d = json.loads(ler(up))
        except json.JSONDecodeError:
            d = {}
            f["avisos"].append(f"{up.name} não foi lido")
        f["versao"] = d.get("EngineAssociation") or "código-fonte"
        f["pacotes"] = [p["Name"] for p in d.get("Plugins", []) if p.get("Enabled") and "Name" in p]
        m = re.search(r"^GameDefaultMap=(.+)$", ler(raiz / "Config" / "DefaultEngine.ini"), re.M)
        if m:
            f["cenas"].append(m.group(1).strip() + " (inicial)")
    tamanhos = []
    for p in andar(raiz):
        rel = p.relative_to(raiz)
        ext = p.suffix.lower()
        f["cont"][ext] = f["cont"].get(ext, 0) + 1
        if ext == ".umap" and len(f["cenas"]) < 40:
            f["cenas"].append(str(rel))
        if ext in CODIGO:
            if TERCEIROS & set(rel.parts[:-1]):
                f["terceiros"] += 1
                continue
            t = ler(p)
            n = t.count("\n") + 1
            f["codigo"] += 1
            f["linhas"] += n
            tamanhos.append((n, str(rel)))
            chave = "/".join(rel.parts[:-1][:4]) or "."
            f["pastas"][chave] = f["pastas"].get(chave, 0) + 1
            f["salvar"] |= {v for k, v in SALVAR.items() if k in t}
            f["testes"] += bool(re.search(r"\[(Unity)?Test\]|IMPLEMENT_\w*AUTOMATION_TEST", t))
            for i, l in enumerate(t.splitlines(), 1):
                if (m := NOTA.search(l)):
                    f["notas"].append((m.group(1), f"{rel}:{i}", m.group(2).strip(" */")[:100]))
        elif ext in (".md", ".pdf", ".docx", ".txt") and not (TERCEIROS & set(rel.parts[:-1])) and p.stat().st_size > 200:
            if rel.parts[0] != "docs" or not (raiz / "docs" / "ESTADO.md").exists():
                if not re.search(r"licen[cs]e|notice|manifest|projectversion|third", p.name, re.I):
                    f["docs"].append(str(rel))
        elif p.name == "sprint-status.yaml":
            f["bmad"] = p
    f["maiores"] = sorted(tamanhos, reverse=True)[:5]
    if git(raiz, "rev-parse", "--is-inside-work-tree") == "true":
        f["git"] = {
            "commits": int(git(raiz, "rev-list", "--count", "HEAD") or 0),
            "ultimo": git(raiz, "log", "-1", "--format=%cs") or "sem commits",
            "pessoas": len({x for x in (git(raiz, "log", "--format=%ae") or "").splitlines() if "bot" not in x}),
            "pendente": len((git(raiz, "status", "--porcelain") or "").splitlines()),
            "marcas": (git(raiz, "tag", "--sort=-creatordate") or "").splitlines()[:5],
        }
    else:
        f["git"] = None
    return f


def sugerir(f):
    g = f["git"] or {}
    motivos = []
    completa = g.get("pessoas", 1) > 1 or f["codigo"] > 80 or f["bmad"] is not None
    if g.get("pessoas", 1) > 1:
        motivos.append(f"{g['pessoas']} pessoas no histórico")
    if f["codigo"] > 80:
        motivos.append(f"{f['codigo']} arquivos de código")
    if f["bmad"]:
        motivos.append("planejamento do BMAD com épicos")
    if any(re.match(r"v?[1-9]\d*\.\d", m) for m in g.get("marcas", [])):
        fase = "evolucao"
        motivos.append("há marca de versão publicada")
    elif f["codigo"] >= 5 and f["cenas"]:
        fase = "construcao"
        motivos.append("tem código e cenas, sem versão publicada")
    else:
        fase = "ideia"
        motivos.append("pouco código ou nenhuma cena no build")
    return "completa" if completa else "rapida", fase, motivos


def parado(f):
    try:
        return (datetime.date.today() - datetime.date.fromisoformat(f["git"]["ultimo"])).days
    except (TypeError, ValueError):
        return 0


def resumo(f):
    g = f["git"]
    print(f"Engine: {f['engine'].capitalize()} {f['versao']}")
    print(f"Código: {f['codigo']} arquivos seus, {f['linhas']} linhas ({f['terceiros']} de terceiros à parte), {f['testes']} com teste")
    print(f"Cenas: {len(f['cenas'])} | Pacotes ou plugins: {len(f['pacotes'])} | Salvamento: {', '.join(sorted(f['salvar'])) or 'não encontrado'}")
    print(f"Git: {g['commits']} commits, {g['pessoas']} pessoa(s), último em {g['ultimo']}, {g['pendente']} mudança(s) sem commit" if g else "Git: NÃO HÁ. Resolva antes de aplicar")
    n = {k: sum(x[0] == k for x in f["notas"]) for k in ("TODO", "FIXME", "HACK", "BUG")}
    print("Anotações no código: " + (", ".join(f"{k} {v}" for k, v in n.items() if v) or "nenhuma"))
    print(f"Documentos soltos: {len(f['docs'])}" + (f" ({', '.join(f['docs'][:4])})" if f["docs"] else ""))
    if f["bmad"]:
        print(f"BMAD: {f['bmad'].name} encontrado, será convertido")
    if parado(f) > 365:
        print(f"Parado há {parado(f)} dias: pergunte se é para retomar ou encerrar")
    for a in f["avisos"]:
        print("Aviso: " + a)


def raio_x(f, nome):
    g = f["git"] or {}
    tab = lambda ls: "\n".join(ls) or "Nada encontrado."
    return f"""# Raio-x: {nome}

Gerado em {datetime.date.today().isoformat()} por leitura automática. O que está como "A completar" depende de alguém ler o projeto.

## O que o dono quer fazer agora
A completar

## Em 5 linhas
A completar

## Fatos
- Engine: {f['engine'].capitalize()} {f['versao']}
- Código próprio: {f['codigo']} arquivos, {f['linhas']} linhas, {f['testes']} com teste
- Código de terceiros: {f['terceiros']} arquivos
- Salvamento: {', '.join(sorted(f['salvar'])) or 'não encontrado'}
- Git: {f"{g['commits']} commits, {g['pessoas']} pessoa(s), último em {g['ultimo']}" if g else 'não há'}

### Cenas ou níveis
{tab([f'- {c}' for c in f['cenas'][:40]])}

### Pacotes ou plugins
{tab([f'- {c}' for c in f['pacotes']])}

### Onde está o código
{tab([f'- {k}: {v}' for k, v in sorted(f['pastas'].items(), key=lambda x: -x[1])[:12]])}

### Arquivos maiores
{tab([f'- {n} linhas: {c}' for n, c in f['maiores']])}

## Como rodar e gerar build
A completar

## Caminho do jogo
A completar: abre, menu, partida, fim, salvamento, com arquivos

## Sistemas
| Sistema | Onde | Depende de | Estado |
|---|---|---|---|
| A completar | | | |

## Números do jogo
A completar

## Regras que o código já segue
A completar

## Riscos
| Risco | Onde | O que pode quebrar |
|---|---|---|
| A completar | | |

## Documentos que já existiam
{tab([f'- {c}' for c in f['docs'][:40]])}

## Anotações no código para triar
{tab([f'- {k} {onde}: {txt}' for k, onde, txt in f['notas'][:60]])}
{f"... e mais {len(f['notas']) - 60}" if len(f['notas']) > 60 else ''}

## Deduções a confirmar
A completar

## Não olhei
A completar
"""


def importar_bmad(f, raiz, projeto):
    itens, dentro = [], False
    for l in ler(f["bmad"]).splitlines():
        if re.match(r"development_status\s*:", l):
            dentro = True
        elif dentro and l and not l[0].isspace() and not l.startswith("#"):
            dentro = False
        elif dentro and (m := re.match(r"\s+([\w.-]+)\s*:\s*[\"']?([\w-]+)", l)):
            itens.append(m.groups())
    base = raiz / "docs" / "producao"
    if any((base / "tarefas").glob("T*.md")):
        print("mantido  tarefas que já existiam (BMAD não importado de novo)")
        return
    ent, n = {}, 0
    for chave, est in itens:
        if (m := re.fullmatch(r"epic-(\d+)", chave)):
            ident = f"E{int(m.group(1)):02d}"
            ent[m.group(1)] = ident
            estado = {"done": "feita", "in-progress": "fazendo", "contexted": "fazendo"}.get(est, "fila")
            projeto.escrever(base / "entregas" / f"{ident}-epico-{m.group(1)}.md",
                             f"---\nid: {ident}\nestado: {estado}\n---\n# {ident} Épico {m.group(1)} (BMAD)\n\n" + projeto.MODELOS["entrega"])
    for chave, est in itens:
        m = re.match(r"(\d+)-(\d+)-(.+)", chave)
        if not m or chave.endswith("-retrospective"):
            continue
        n += 1
        estado = ESTADOS.get(est, "fila")
        corpo = projeto.MODELOS["tarefa"].replace("Documentos e decisões que valem aqui:", f"História original do BMAD: {chave}\nDocumentos e decisões que valem aqui:")
        if estado in ("pronta", "fazendo", "revisar"):
            corpo = corpo.replace("- [ ] Dado ___, quando ___, então ___", f"- [ ] Critérios na história original {chave}")
        if estado == "feita":
            corpo = corpo.rstrip() + "\nImportada como feita do BMAD. Não conferida de novo.\n"
        projeto.escrever(base / "tarefas" / f"T{n:03d}-{m.group(3)[:50]}.md",
                         f"---\nid: T{n:03d}\nestado: {estado}\nentrega: {ent.get(m.group(1), 'nenhuma')}\nskills: a escolher\n---\n"
                         f"# T{n:03d} {m.group(3).replace('-', ' ').capitalize()}\n\n" + corpo)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("acao", choices=["analisar", "aplicar"])
    p.add_argument("--raiz", default=".")
    p.add_argument("--trilha", choices=["rapida", "completa"])
    p.add_argument("--fase", choices=["ideia", "plano", "construcao", "lancamento", "evolucao"])
    a = p.parse_args()
    inicio = pathlib.Path(a.raiz).resolve()
    if not inicio.is_dir():
        sys.exit(f"Erro: a pasta {inicio} não existe.")
    raiz, engine = achar_raiz(inicio)
    if raiz != inicio:
        print(f"Projeto achado em {raiz}")
    ja = (raiz / "docs" / "ESTADO.md").exists()
    f = coletar(raiz, engine)
    trilha, fase, motivos = sugerir(f)
    if a.acao == "analisar":
        resumo(f)
        print(f"\nSugestão: trilha {trilha}, fase {fase} ({'; '.join(motivos)})")
        if ja:
            print("Este projeto já tem docs/ESTADO.md: use a jogo-maestro.")
        return
    if ja:
        sys.exit("Este projeto já foi adotado (docs/ESTADO.md existe). Use a jogo-maestro.")
    if not f["git"]:
        sys.exit("Sem controle de versão. Rode 'git init' e faça um commit antes de aplicar.")
    pasta = pathlib.Path(__file__).resolve().parents[2] / "jogo-maestro" / "scripts"
    if not (pasta / "projeto.py").exists():
        sys.exit("Erro: a skill jogo-maestro precisa estar na mesma pasta que esta.")
    sys.dont_write_bytecode = True
    sys.path.insert(0, str(pasta))
    import projeto
    trilha, fase = a.trilha or trilha, a.fase or fase
    projeto.iniciar(argparse.Namespace(trilha=trilha, engine=f"{engine.capitalize()} {f['versao']}"), raiz)
    e = raiz / "docs" / "ESTADO.md"
    marca = next((m for m in f["git"]["marcas"] if re.match(r"v?[1-9]\d*\.\d", m)), "nenhuma")
    e.write_text(e.read_text(encoding="utf-8").replace("fase: ideia", f"fase: {fase}", 1)
                 .replace("versao_publicada: nenhuma", f"versao_publicada: {marca}", 1)
                 .replace("Projeto iniciado", "Projeto existente adotado", 1), encoding="utf-8")
    projeto.escrever(raiz / "docs" / "tecnico" / "raio-x.md", raio_x(f, raiz.name))
    if f["bmad"]:
        importar_bmad(f, raiz, projeto)
    print("\nFalta entender o projeto: complete docs/tecnico/raio-x.md e escreva docs/design/jogo.md.")


if __name__ == "__main__":
    main()
