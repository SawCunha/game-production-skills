#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Instala o conjunto de skills de jogo em um projeto, para Claude Code, OpenCode e Antigravity (agy).

  sh install.sh                                    no projeto da pasta atual
  sh install.sh PASTA_DO_JOGO                      em outra pasta
  sh install.sh PASTA_DO_JOGO --para claude,agy    escolhe os agentes
  sh install.sh PASTA_DO_JOGO --parceiras          lista as skills de outros autores e sai
  sh install.sh PASTA_DO_JOGO --simular            só mostra o que faria
  sh install.sh PASTA_DO_JOGO --conferir           diz se está tudo certo, sem mudar nada
  sh install.sh PASTA_DO_JOGO --remover            desfaz a instalação

Rodar de novo atualiza e mantém as escolhas da última vez.

O que ele faz, tudo dentro do projeto:
  .claude/skills/ e CLAUDE.md      as skills (deste conjunto e de outros autores) e um bloco de instrução, para o Claude Code
  .agents/skills/ e AGENTS.md      o mesmo, para OpenCode e Antigravity
  .claude/agents/, .opencode/agents/, .agents/agents/
                                   os subagentes que pesquisam, planejam, programam e revisam
  .claude/settings.json            no Claude Code, o espaço da lista de skills, os arquivos protegidos e os hooks
  .claude/rules/                   lembretes por tipo de arquivo. No Antigravity, .agents/rules e .agents/hooks.json
                                   No OpenCode, .opencode/rules e .opencode/plugins/game-skills.js
  .mcp.json, opencode.json e .agents/mcp_config.json
                                   os servidores MCP do MeshMind (Blender) e do ArtCraft. --sem-mcp deixa de fora
  .skills-jogo/install.json     versão e escolhas, para atualizar e remover direito
  .skills-jogo/config.toml         idiomas, código e equipe; config.user.toml guarda as suas preferências
  .skills-jogo/licenses/           a licença de cada pacote de outro autor
  .gitignore                       deixa fora do git as cópias das skills que você editou

Não mexe em Assets/, Content/, Source/ nem ProjectSettings/.
"""
import argparse
import datetime
import hashlib
import json
import os
import pathlib
import re
import shutil
import stat
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor

AQUI = pathlib.Path(__file__).resolve().parent
ORIGEM = AQUI / "skills"
SUBAGENTES = AQUI / "agents"
REGRAS = AQUI / "rules"
VERSAO = (AQUI / "VERSION").read_text(encoding="utf-8").strip()
INICIO, FIM = "<!-- skills-jogo:inicio -->", "<!-- skills-jogo:fim -->"
BLOCO = f"""{INICIO}
## Game skills
**Using these skills is mandatory** for any work on this game: idea, design, code, editor, art, test, fix, release. Before the first action, load `game-maestro`, and before each subject, the skill for it. Your own knowledge completes a skill and does not replace it. Only the user can waive this, by saying so. A question or a chat needs no skill. If none exists for the subject, say so and go on.
The project state is in `docs/`. **Read `docs/INDEX.md` first** and open only the files, or the sections, that the task needs: `uv run PASTA/game-maestro/scripts/docs.py read FILE "Section"`, `... find "words"`. After changing `docs/`, `... docs.py index`.
Development always uses subagents: `game-researcher` researches, `game-planner` writes the plan, `game-programmer`
builds each package (several at once), `game-reviewer` reviews and `game-tester` tests the running game. Story, lines, art (`game-artist`, `game-art-reviewer`) and prototypes too: **whoever makes it does not check it**. Not using a subagent where the skill asks for one? Say so before starting, in one line, with the reason, and record it with `uv run PASTA/game-maestro/scripts/work.py add`. How: `PASTA/game-maestro/references/team.md`.
Unsure which skill to use: `uv run PASTA/game-maestro/scripts/route.py search "subject" --engine ENGINE`.
The skill list shows shortened descriptions, so search when a name looks close.

How to reason, reply, document and write code comes from the configuration below. `config.user.toml` wins over `config.toml`, and what the user asks in the conversation wins over both.
CONFIG
Meaning of each key: `PASTA/game-maestro/references/configuration.md`. File names, frontmatter keys and states are always in English, as the skills show. In `docs/versions/`, read only the current version (`working_version` in `docs/STATUS.md`): `project.py search` looks into earlier ones when needed.EXTRA
{FIM}
"""
# OpenCode e Antigravity leem .agents/skills no projeto; o Claude Code só lê .claude/skills
AGENTES = {
    "claude": ("Claude Code", ".claude/skills", "CLAUDE.md"),
    "opencode": ("OpenCode", ".agents/skills", "AGENTS.md"),
    "agy": ("Antigravity (agy)", ".agents/skills", "AGENTS.md"),
}
PASTA_REGRAS = {"claude": ".claude/rules", "agy": ".agents/rules", "opencode": ".opencode/rules"}
PLUGIN = ".opencode/plugins/game-skills.js"
MCP = {"claude": ".mcp.json", "opencode": "opencode.json", "agy": ".agents/mcp_config.json"}
MCP_AGY = MCP["agy"]  # tem o caminho desta máquina: fora do git, se só tiver o que é do instalador
MESHMIND = "modelagem-meshmind"
ESPERA = {"meshmind": 3600}  # segundos por ferramenta: esqueleto, textura e modelo por IA levam minutos, e o padrão dos agentes é de 1 a 3
ESPERA_COMUM = 600
DA_MAQUINA = re.compile(r"MESHMIND_(?!ALLOW_)\w+|BLENDER_BIN|TEXT_ENCODER_DEVICE")  # ajustes do MeshMind, com caminhos deste computador
PASTA_SUB = {"claude": ".claude/agents", "opencode": ".opencode/agents", "agy": ".agents/agents"}
# Usados se o OpenCode não responder na hora de instalar
MODELOS_OPENCODE = {"haiku": "anthropic/claude-haiku-5-5", "sonnet": "anthropic/claude-sonnet-5-6", "opus": "anthropic/claude-opus-5-6"}
# Fração do contexto para a lista de skills. O padrão do Claude Code é 0.01 e corta descrições com mais de cem skills.
AJUSTE, LISTA = "skillListingBudgetFraction", 0.12
COMENTARIO = "# Skills de jogo: refaça com o instalador"
IGNORAR = [".skills-jogo/previous/", ".skills-jogo/evidence/", ".skills-jogo/state.json", ".skills-jogo/agents.log", ".skills-jogo/config.user.toml"]
# Continuam com a descrição inteira na lista: são a porta de entrada. As outras ficam com o começo dela
FRENTE = {"game-maestro", "game-adopt", "game-task", "game-fix", "game-improve", "game-change", "game-release", "game-test-rounds", "game-tools", "gd-idea", "gd-story"}
ANTIGAS = [".skills-jogo/biblioteca/"]  # linha que versões antigas punham
PULAR = {"Library", "Temp", "Intermediate", "Saved", "Binaries", "DerivedDataCache", "node_modules"}


def detectar(pasta):
    if (pasta / "ProjectSettings" / "ProjectVersion.txt").is_file():
        return "unity"
    if any(pasta.glob("*.uproject")):
        return "unreal"
    return None


def perguntar(texto):
    """Pergunta mesmo com 'curl | sh', em que a entrada padrão é o próprio script. None se não há terminal."""
    try:
        if sys.stdin and sys.stdin.isatty():
            return input(texto).strip()
        if os.name == "posix":
            with open("/dev/tty", "r+b", buffering=0) as t:
                t.write(texto.encode())
                return t.readline().decode(errors="ignore").strip()
    except (OSError, EOFError):
        pass
    return None


def escolher(titulo, opcoes):
    print(titulo)
    for n, o in enumerate(opcoes, 1):
        print(f"  {n}. {o}")
    while (r := perguntar(f"Número (1 a {len(opcoes)}, Enter cancela): ")) is not None:
        if not r:
            sys.exit("Cancelado. Nada foi mudado.")
        if r.isdigit() and 1 <= int(r) <= len(opcoes):
            return int(r) - 1
    return None


def agentes(texto):
    nomes = list(AGENTES) if texto.strip() == "todos" else [x.strip().lower() for x in texto.split(",") if x.strip()]
    if not nomes or set(nomes) - set(AGENTES):
        raise argparse.ArgumentTypeError(f"use {', '.join(AGENTES)} ou todos, separados por vírgula")
    return [n for n in AGENTES if n in nomes]


def escolher_agentes(raiz, sim):
    """Sugere os que estão no computador ou já usados no projeto e deixa a pessoa trocar."""
    pistas = {"claude": (".claude", "CLAUDE.md"), "opencode": (".opencode", "opencode.json", "opencode.jsonc"), "agy": (".agents", "GEMINI.md")}
    achados = [n for n in AGENTES if shutil.which(n) or any((raiz / x).exists() for x in pistas[n])] or ["claude"]
    if sim:
        return achados
    print("\nPara quais agentes instalar?")
    for n, (nome, (titulo, pasta, *_)) in enumerate(AGENTES.items(), 1):
        print(f"  {n}. {titulo:<18} {pasta}{'   (achei aqui)' if nome in achados else ''}")
    padrao = ",".join(str(list(AGENTES).index(x) + 1) for x in achados)
    while r := perguntar(f"Números separados por vírgula (Enter = {padrao}): "):
        ns = r.replace(",", " ").split()
        if all(x.isdigit() and 1 <= int(x) <= len(AGENTES) for x in ns):
            return [x for n, x in enumerate(AGENTES, 1) if str(n) in ns]
    return achados


sys.dont_write_bytecode = True
sys.path.insert(0, str(ORIGEM / "game-maestro" / "scripts"))
import config  # noqa: E402
import hooks  # noqa: E402
import route as rota  # noqa: E402

MAESTROS = ("game-maestro", "jogo-maestro")  # o segundo é o nome de antes da 1.2.0


def pacotes(engine, vale=None):
    """Os pacotes da engine. Com a configuração em mãos, sem os que ela não libera, como os geradores de som por IA."""
    return [n for n, r in rota.do_grupo([engine]) if not vale or not r.get("pede") or vale[r["pede"][0]] in r["pede"][1]]


COMO = """
Como elas entram:
  - Na pasta de skills do agente, junto das outras. Você chama qualquer uma pelo nome.
  - Baixadas com git, na última versão que o autor publicou. Quem não publica versões vem no estado atual do repositório.
  - Se a nova não baixar ou perder alguma skill, entra a que foi conferida.
  - Texto novo de outro autor entra sem ter sido lido antes. Para só usar as conferidas: partners = "checked" em .skills-jogo/config.toml.
  - Só as pastas das skills são copiadas: nenhum plugin ou gancho é ativado. Do MeshMind, o servidor MCP também é ligado; --sem-mcp deixa de fora.
  - Quando uma tem erro conhecido, entra uma nota no começo do SKILL.md dela."""


def encurtar(fontes, pasta):
    """Copia as skills com a descrição curta. A inteira fica num comentário do cabeçalho, onde a busca lê."""
    saida = {}
    for n, fonte in fontes.items():
        c = rota.cabecalho(fonte / "SKILL.md")
        curta = c and rota.resumir(c[1])
        if n in FRENTE or not c or curta == c[1]:
            saida[n] = fonte
            continue
        saida[n] = pasta / n
        shutil.copytree(fonte, saida[n], ignore=shutil.ignore_patterns("__pycache__"))
        s = saida[n] / "SKILL.md"
        t = s.read_bytes().decode("utf-8")
        novo = f"description: {json.dumps(curta, ensure_ascii=False)}\n{rota.INTEIRA} {c[1]}\n"
        s.write_bytes(re.sub(r"^description:.*?\n(?=\S)", lambda _: novo, t, count=1, flags=re.M | re.S).encode("utf-8"))
    return saida


def git(*args):
    r = subprocess.run(["git", *args], capture_output=True, text=True, encoding="utf-8", errors="replace")
    return r.returncode == 0, (r.stdout or r.stderr).strip()


def numeros(tag, modelo):
    """Os números de uma tag do mesmo formato da conhecida (v5.4.0, release-2026-12-29-4), ou None. Beta só vale se a conhecida for."""
    formato = re.compile(r"(\D*)(\d+(?:[.-]\d+)*)(.*)")
    (antes, _, fim), m = formato.fullmatch(modelo).groups(), formato.fullmatch(tag)
    if not m or m[1] != antes or (m[3] and not fim):
        return None
    return [int(x) for x in re.findall(r"\d+", m[2])]


def ultima(r):
    """(commit, nome) da última versão do autor. Quem publica versões: a mais nova, se for depois da conferida. Quem não publica: o estado atual."""
    ok, saida = git("ls-remote", r["url"], "HEAD", "refs/tags/*")
    if not ok:
        return None
    refs = dict(reversed(x.split("\t")) for x in saida.splitlines() if "\t" in x)
    if "tag" not in r:
        return (refs["HEAD"], refs["HEAD"][:7]) if "HEAD" in refs else None
    achadas = [(n, t) for x in refs if x.startswith("refs/tags/") and not x.endswith("^{}") and (n := numeros(t := x.removeprefix("refs/tags/"), r["tag"]))]
    n, tag = max(achadas, default=(None, None))
    if not n or n <= numeros(r["tag"], r["tag"]):
        return r["commit"], r["commit"][:7]  # a conferida já é igual ou mais nova que a última publicada
    return refs.get(f"refs/tags/{tag}^{{}}", refs[f"refs/tags/{tag}"]), tag


def atende(r, tag):
    """A versão chega à mínima do pacote ('minimo')? Quem não tem mínima aceita qualquer uma."""
    return "minimo" not in r or bool(tag and (n := numeros(tag, r["tag"])) and n >= numeros(r["minimo"], r["tag"]))


def baixar_ultima(nome, r, novo, tmp):
    """A versão nova, ou a conferida se a nova não baixar ou perder alguma skill. Devolve (skills, erro, commit, recado)."""
    recado = ""
    if novo and novo[0] != r["commit"]:
        try:
            skills, erro = baixar(nome, r | {"commit": novo[0], "nova": True}, tmp)
        except (OSError, AttributeError, UnicodeDecodeError) as e:
            skills, erro = {}, str(e)
        faltam = set(r["skills"]) - set(skills)
        if not erro and not faltam:
            return skills, None, novo[0], f"versão {novo[1]}, mais nova que a conferida"
        recado = f"a versão {novo[1]} " + ("não baixou" if erro else f"não tem mais {', '.join(sorted(faltam)[:3])}") + "; ficou a conferida"
        for x in (tmp / nome, tmp / f"{nome}.pronto"):
            if x.exists():
                apagar(x)
    if not atende(r, r.get("tag")):
        return {}, f"{recado.split(';')[0]}, e a conferida é anterior à {r['minimo']}, a mínima aceita", r["commit"], ""
    skills, erro = baixar(nome, r, tmp)
    return skills, erro, r["commit"], recado


def baixar(nome, r, tmp):
    """Baixa o repositório na versão fixa e monta as skills como vão ficar. Devolve ({nome: pasta}, erro)."""
    d, pronto = tmp / nome, tmp / f"{nome}.pronto"
    passos = [("init", "-q", str(d)), ("-C", str(d), "config", "core.longpaths", "true"), ("-C", str(d), "remote", "add", "origin", r["url"])]
    if r.get("pastas"):
        passos.append(("-C", str(d), "sparse-checkout", "set", *r["pastas"]))
    passos += [("-C", str(d), "fetch", "-q", "--depth", "1", "--filter=blob:none", "origin", r["commit"]), ("-C", str(d), "checkout", "-q", "--detach", "FETCH_HEAD")]
    for x in passos:
        ok, msg = git(*x)
        if not ok:
            return {}, msg[:200]
    return montar(d, pronto, r), None


def montar(d, pronto, r):
    prefixo, quais, saida = r.get("prefixo", ""), set(r["skills"]), {}
    for f in sorted(d.rglob("SKILL.md")):
        c = rota.cabecalho(f)
        if not c or prefixo + c[0] not in quais or prefixo + c[0] in saida:
            continue
        nome = prefixo + c[0]
        alvo = saida[nome] = pronto / nome
        shutil.copytree(f.parent, alvo, ignore=shutil.ignore_patterns("__pycache__", ".git"))
        for x in r.get("copiar", {}).get(nome, []):
            shutil.copytree(d / x, alvo / pathlib.PurePosixPath(x).name, dirs_exist_ok=True)
        for m in alvo.rglob("*.md") if r.get("trocas") else []:
            t = novo = m.read_bytes().decode("utf-8")
            for a, b in r["trocas"]:
                novo = novo.replace(a, b)
            if novo != t:
                m.write_bytes(novo.encode("utf-8"))
        s = alvo / "SKILL.md"
        t = novo = s.read_bytes().decode("utf-8")
        if prefixo:
            novo = re.sub(r"^name:.*?$", f"name: {nome}", novo, count=1, flags=re.M)
        if nome in rota.AVISOS:
            fim = re.match(r"---\r?\n.*?\r?\n---[ \t]*\r?\n", novo, re.S).end()
            novo = novo[:fim] + f"\n> **Note from skills-jogo, not from the author{' (written for an earlier version)' if r.get('nova') else ''}:** {rota.AVISOS[nome]}\n" + novo[fim:]
        if novo != t:
            s.write_bytes(novo.encode("utf-8"))
    for nome, itens in r.get("apoio", {}).items():
        saida[nome] = pronto / nome
        saida[nome].mkdir(parents=True)
        for x in itens:
            (shutil.copytree if (d / x).is_dir() else shutil.copy)(d / x, saida[nome] / x)
    return saida


def craft(nome):
    """O programa de comando de um app do ArtCraft: na variável, no terminal ou onde ele se instala."""
    exe, app = f"{nome}-cli", nome.removesuffix("craft").capitalize() + "Craft"
    dado = os.environ.get(f"{nome.upper()}_CLI", "")
    if dado and pathlib.Path(dado).is_file():
        return str(pathlib.Path(dado).resolve())
    if shutil.which(exe):
        return exe  # sem o caminho inteiro, serve para os outros do projeto
    lugares = [pathlib.Path(f"/Applications/{app}.app/Contents/MacOS/{exe}"), pathlib.Path.home() / f"Applications/{app}.app/Contents/MacOS/{exe}"]
    lugares += [pathlib.Path(os.environ[v]) / meio / app / f"{exe}.exe" for v, meio in (("ProgramFiles", ""), ("LOCALAPPDATA", "Programs")) if os.environ.get(v)]
    return next((str(x) for x in lugares if x.is_file()), None)


def servidores(vale, commit):
    """({nome: [comando, argumentos...]}, programas do ArtCraft que faltam)."""
    quer, faltam = {}, []
    if commit and vale["mcp.meshmind"]:
        # O servidor é o do mesmo commit das skills, para os dois combinarem
        quer["meshmind"] = ["uvx", "--python", ">=3.11", "--from", f"meshmind[qa] @ git+{rota.REPOS[MESHMIND]['url'].removesuffix('.git')}@{commit}", "meshmind", "serve"]
    pasta = vale["art.sources"]
    for nome in dict.fromkeys(re.findall(r"[a-z]+craft", vale["mcp.artcraft"].lower())):
        if exe := craft(nome):
            sem_janela = [] if nome in ("soundcraft", "loopcraft") else ["--headless"]  # nestes dois, as pastas já bastam
            quer[nome] = [exe, "mcp", *sem_janela, "--automation-read-root", pasta, "--automation-write-root", pasta]
        else:
            faltam.append(nome)
    return quer, faltam


def opencode_novo(d):
    """Da versão 2 em diante, os servidores ficam em mcp.servers. Vale o que o arquivo já usa, e depois o programa instalado."""
    mcp = d.get("mcp") or {}
    if mcp:
        return isinstance(mcp.get("servers"), dict) and "type" not in mcp["servers"]
    exe = shutil.which("opencode")
    try:
        saida = subprocess.run([exe, "--version"], capture_output=True, text=True, timeout=20).stdout if exe else ""
    except (OSError, subprocess.SubprocessError):
        saida = ""
    m = re.search(r"(\d+)\.\d+", saida)
    return not m or int(m[1]) >= 2


def modelos_opencode(raiz):
    """O nome do modelo muda com o provedor da pessoa: pergunta ao próprio OpenCode e pega o mais novo de cada família."""
    achados, exe = {}, shutil.which("opencode")
    if exe:
        try:
            saida = subprocess.run([exe, "models"], cwd=raiz if raiz.is_dir() else None, stdin=subprocess.DEVNULL, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=40).stdout
        except (OSError, subprocess.TimeoutExpired):
            saida = ""
        for linha in saida.split():
            if m := re.fullmatch(r"([\w-]+)/(?:[\w-]+/)?claude-(haiku|sonnet|opus)-(\d{1,2})(?:[-.](\d{1,2}))?", linha):
                nota = (m[1] == "anthropic", int(m[3]), int(m[4] or 0))
                achados[m[2]] = max(achados.get(m[2], (nota, linha)), (nota, linha))
    return {f: achados[f][1] if f in achados else padrao for f, padrao in MODELOS_OPENCODE.items()}, set(MODELOS_OPENCODE) - set(achados)


# O que cada subagente já recebe por inteiro ao começar, sem depender de ele lembrar de abrir. LANG vira a linguagem da engine
OBRIGATORIAS = {"game-planner": ["ponytail"], "game-programmer": ["code-quality-LANG", "ponytail"],
                "game-reviewer": ["code-quality-LANG", "ponytail-review"], "game-tester": ["game-test-rounds"],
                "game-writer": ["gd-story"], "game-story-editor": ["gd-validate-story"]}  # os de arte escolhem entre 2D e 3D pelo pedido


def obrigatorias(nome, engine, tem, enxuto):
    lingua = {"unity": "csharp", "unreal": "cpp"}[engine]
    return [s for s in (x.replace("LANG", lingua) for x in OBRIGATORIAS.get(nome, [])) if s in tem and (enxuto or not s.startswith("ponytail"))]


def subagente(texto, ferramenta, modelos, skills=()):
    """Os arquivos em agents/ estão no formato do Claude Code. Traduz o cabeçalho para as outras ferramentas."""
    # O Claude Code põe o conteúdo destas skills no contexto do subagente. O OpenCode não tem isso: lá vale o texto do arquivo
    if ferramenta == "claude":
        return texto.replace("\n---\n", "\nskills:\n" + "".join(f"  - {s}\n" for s in skills) + "---\n", 1) if skills else texto
    _, topo, corpo = texto.split("---\n", 2)
    c = dict(x.split(": ", 1) for x in topo.splitlines())
    novo = [f"name: {c['name']}", f"description: {c['description']}"]
    if ferramenta == "opencode":
        novo += ["mode: subagent", f"model: {modelos[c['model']]}"] + ([f"variant: {c['effort']}"] if "effort" in c else [])
        so_le = "Edit" in c.get("disallowedTools", "").split(", ") or ("tools" in c and "Edit" not in c["tools"].split(", "))
        novo += ["permission:", "  task: deny"] + (["  edit: deny"] if so_le else [])
    else:  # o Antigravity só aceita níveis, não nome de modelo nem esforço
        novo += [f"model: {'flash' if c['model'] == 'haiku' else 'pro'}", "subagent: true", "mainAgent: false"]
        novo += ["skills:"] + [f"  - ../skills/{s}" for s in skills] if skills else []
    return "---\n" + "\n".join(novo) + "\n---\n" + corpo


def regra(texto, ferramenta, engine):
    """Uma rule no formato da ferramenta, ou None se é de outra engine."""
    _, topo, corpo = texto.split("---\n", 2)
    c = dict(x.split(": ", 1) for x in topo.splitlines())
    if c["engine"] not in (engine, "both"):
        return None
    if ferramenta == "claude":
        return "---\npaths:\n" + "".join(f'  - "{g}"\n' for g in c["globs"].split(", ")) + "---\n" + corpo
    if ferramenta == "opencode":  # quem lê é o nosso plugin
        return f'---\nglobs: {c["globs"]}\n---\n' + corpo
    titulo = re.search(r"^# (.+)", corpo, re.M)[1]
    return f'---\ntrigger: glob\nglobs: "{c["globs"]}"\ndescription: "{titulo}"\n---\n' + corpo


def meu_hook(x):
    return "game-maestro/scripts/hooks.py" in json.dumps(x)


def hooks_claude():
    def h(quando, tempo):
        return [{"type": "command", "command": "uv", "args": ["run", "--quiet", "--no-project", "--script", "${CLAUDE_PROJECT_DIR}/.claude/skills/game-maestro/scripts/hooks.py", quando], "timeout": tempo}]
    return {"SessionStart": [{"hooks": h("start", 20)}], "PreToolUse": [{"matcher": "Bash|PowerShell|Agent|Task|mcp__meshmind__neural_.*", "hooks": h("guard", 10)}],
            "SubagentStop": [{"matcher": "game-planner", "hooks": h("finish", 60)}], "Stop": [{"hooks": h("finish", 60)}]}


def hooks_agy():
    # O caminho sai da pasta do hooks.json, que é .agents/
    def h(quando, tempo):
        return {"type": "command", "command": f"uv run --quiet --no-project --script skills/game-maestro/scripts/hooks.py {quando} --tool agy", "timeout": tempo}
    return {"SessionStart": [h("start", 20)], "PreToolUse": [{"matcher": "run_command|write_file|edit_file", "hooks": [h("guard", 10)]}], "Stop": [h("finish", 60)]}


def resumo(texto):
    return hashlib.sha256(texto.replace("\r\n", "\n").encode("utf-8")).hexdigest()[:16]


def so_skills(nomes):
    """Conta sem as pastas de apoio, que não são skills."""
    apoio = {n for r in rota.REPOS.values() for n in r.get("apoio", {})}
    return sum(n not in apoio for n in nomes)


def para_engine(nomes, engine):
    return [n for n in nomes if rota.serve(n, engine)]


def escolher_pacotes(engine, sim):
    """Mostra o que vem de outros autores e devolve os pacotes a pular."""
    print("\nSkills de outros autores")
    rota.parceiras(argparse.Namespace(grupos=[engine], nomes=False))
    print(COMO)
    nomes = pacotes(engine)
    if sim:
        return []
    while r := perguntar("\nEnter instala todas. Para deixar de fora, os números; para nenhuma, 0: "):
        ns = r.replace(",", " ").split()
        if ns == ["0"]:
            return nomes
        if all(x.isdigit() and 1 <= int(x) <= len(nomes) for x in ns):
            return [nomes[int(x) - 1] for x in ns]
    return []


def achar_projeto(pasta):
    """Procura o projeto na pasta, nas de cima (a pessoa pode estar em Assets/) e até dois níveis abaixo."""
    if detectar(pasta):
        return pasta
    casa = pathlib.Path.home()
    for p in pasta.parents:
        if p == casa:
            break
        if detectar(p):
            return p
    achados = []
    for padrao in ("*", "*/*"):
        try:
            achados += [p for p in sorted(pasta.glob(padrao)) if p.is_dir() and not any(x.startswith(".") or x in PULAR for x in p.relative_to(pasta).parts) and detectar(p)]
        except OSError:
            pass
    if not achados:
        return None
    n = escolher(f"Achei projeto dentro de {pasta}. Em qual instalar?", [f"{p.relative_to(pasta).as_posix()} ({detectar(p)})" for p in achados])
    if n is None:
        sys.exit("Erro: há projeto dentro desta pasta. Indique qual:\n" + "\n".join(f"  {p}" for p in achados))
    return achados[n]


def ler(p):
    """Texto com o fim de linha que a pessoa usa, para não reescrever o arquivo inteiro no git."""
    if not p.exists():
        return "", "\n"
    t = p.read_bytes().decode("utf-8")
    return t.replace("\r\n", "\n"), "\r\n" if "\r\n" in t else "\n"


def impressao(pasta):
    """Resumo do conteúdo. Ignora CRLF, porque o git do Windows troca o fim de linha ao clonar."""
    h = hashlib.sha256()
    for f in sorted((f for f in pasta.rglob("*") if f.is_file() and "__pycache__" not in f.parts), key=lambda f: f.relative_to(pasta).as_posix()):
        h.update(f.relative_to(pasta).as_posix().encode() + b"\0")
        h.update(hashlib.sha256(f.read_bytes().replace(b"\r\n", b"\n")).digest())
    return h.hexdigest()[:16]


def apagar(pasta):
    def solta(funcao, caminho, _):  # no Windows, os arquivos do git são só de leitura
        os.chmod(caminho, stat.S_IWRITE)
        funcao(caminho)
    shutil.rmtree(pasta, onerror=solta)


class Instalador:
    def __init__(self, raiz, simular):
        self.raiz, self.simular = raiz, simular
        self.base = raiz / ".skills-jogo"
        self.licencas = self.base / "licenses"
        self.anterior = self.base / "previous" / datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
        self.ficha = self.base / "install.json"
        self.antes = {}
        if self.ficha.exists():
            try:
                d = json.loads(self.ficha.read_text(encoding="utf-8"))
                self.antes = d if isinstance(d, dict) and isinstance(d.get("skills", {}), dict) else {}
            except ValueError:
                print(f"  Aviso: {self.rel(self.ficha)} está ilegível. Vou tratar como primeira instalação.")
        self.instaladas = {p: dict(s) for p, s in self.antes.get("skills", {}).items()}
        self.pacotes = dict(self.antes.get("pacotes", {}))
        self.subagentes = dict(self.antes.get("subagentes", {}))
        self.regras = dict(self.antes.get("regras", {}))
        self.protecao = dict(self.antes.get("protecao", {}))
        self.mcp, self.so_nosso = {}, False

    def pastas(self):
        """Onde há skills nossas. Sem ficha (antes da 1.1.0), só podia ser no Claude Code."""
        return list(self.instaladas) or ([".claude/skills"] if any((self.raiz / ".claude" / "skills" / n).is_dir() for n in MAESTROS) else [])

    def diz(self, acao, alvo):
        print(f"  {'faria: ' if self.simular else ''}{acao:<10} {alvo}")

    def rel(self, p):
        return p.relative_to(self.raiz).as_posix()

    def retirar(self, onde, nome, origem=None):
        """Tira uma skill do projeto. Se a pessoa a editou, guarda em 'previous'."""
        pasta = self.raiz / onde / nome
        atual = impressao(pasta)
        if atual == self.instaladas.get(onde, {}).get(nome) or (origem and atual == impressao(origem)):
            if not self.simular:
                apagar(pasta)
            return
        self.diz("guardada", f"{self.rel(pasta)}, que tinha mudanças (em {self.rel(self.anterior)})")
        if not self.simular:
            destino = self.anterior / self.rel(pasta)
            destino.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(pasta), str(destino))

    def parceiras(self, quais, engine, destinos, tmp, lista, conferidas=False):
        """Baixa só o que mudou de versão ou não está inteiro. Devolve ({skill: pasta}, {skills a manter}, falhou)."""
        fontes, manter, baixa, falhou = {}, set(), [], False
        with ThreadPoolExecutor(8) as grupo:
            novas = dict(zip(quais, grupo.map(lambda n: None if conferidas else ultima(rota.REPOS[n]), quais)))
        for nome in quais:
            antes, r = self.pacotes.get(nome, {}), rota.REPOS[nome]
            nova = novas[nome]
            tag = r.get("tag") if conferidas or (nova and nova[0] == r["commit"]) else nova[1] if nova else antes.get("tag")
            if not atende(r, tag):  # as skills e o servidor da versão velha saem juntos
                self.pacotes.pop(nome, None)
                if nova or conferidas:
                    print(f"  esperando  {nome}: só entra da {r['minimo']} em diante, e a {'conferida' if conferidas else 'última publicada'} é a {tag}. Rode este instalador de novo quando ela sair")
                else:
                    falhou = True
                    print(f"  FALHOU     {nome}: não consegui ver se a {r['minimo']} já saiu")
                continue
            inteiro = antes.get("skills") and self.antes.get("lista") == lista and all(
                (self.raiz / o / s).is_dir() and impressao(self.raiz / o / s) == self.instaladas.get(o, {}).get(s) for o in destinos for s in antes["skills"])
            # A lista deste conjunto pode ter crescido sem o pacote mudar. Instalação de antes não guardava o que pediu
            pedido = sorted(para_engine(rota.REPOS[nome]["skills"], engine))
            inteiro = inteiro and pedido == antes.get("pedido", sorted(antes["skills"]))
            # Sem internet para perguntar, fica a que já está
            if inteiro and (antes.get("commit") == (novas[nome][0] if novas[nome] else rota.REPOS[nome]["commit"]) or (not conferidas and not novas[nome])):
                manter |= set(antes["skills"])
                print(f"  igual      {nome}  {so_skills(antes['skills'])} skill(s)")
            else:
                baixa.append(nome)
        if self.simular:
            for n in baixa:
                print(f"  baixaria   {n}  {rota.REPOS[n]['url']}")
            return fontes, manter, False
        with ThreadPoolExecutor(4) as grupo:
            for nome, (skills, erro, commit, recado) in zip(baixa, grupo.map(lambda n: baixar_ultima(n, rota.REPOS[n], novas[n], tmp), baixa)):
                if erro:
                    falhou = True
                    manter |= set(self.pacotes.get(nome, {}).get("skills", []))  # fica a versão que já estava
                    print(f"  FALHOU     {nome}: {erro}")
                    continue
                skills = {n: skills[n] for n in para_engine(skills, engine)}
                for n in [n for n in skills if (ORIGEM / n).is_dir() or n in fontes]:
                    print(f"  Aviso: já existe outra skill '{n}'. A de {nome} ficou de fora.")
                    del skills[n]
                fontes |= skills
                self.pacotes[nome] = {"commit": commit, "skills": sorted(skills), "pedido": sorted(para_engine(rota.REPOS[nome]["skills"], engine))}
                if "minimo" in rota.REPOS[nome]:
                    self.pacotes[nome]["tag"] = novas[nome][1] if novas[nome] and commit == novas[nome][0] != rota.REPOS[nome]["commit"] else rota.REPOS[nome]["tag"]
                self.licencas.mkdir(parents=True, exist_ok=True)
                textos = [x.read_text(encoding="utf-8", errors="replace") for x in sorted((tmp / nome).iterdir()) if x.is_file() and re.match(r"licen[sc]e", x.name, re.I)]
                if textos:  # alguns autores usam mais de uma licença
                    (self.licencas / f"{nome}.txt").write_text("\n\n".join(textos), encoding="utf-8")
                print(f"  baixada    {nome}  {so_skills(skills)} skill(s)  ({rota.REPOS[nome]['licenca']})" + (f"  {recado}" if recado else ""))
        return fontes, manter, falhou

    def copiar(self, onde, fontes, manter=()):
        """Deixa em 'onde' as skills de 'fontes', sem tocar nas de 'manter' nem nas que são da pessoa."""
        alvo = self.raiz / onde
        minhas = self.instaladas.get(onde, {})
        deste = {d.name for d in ORIGEM.iterdir()} | (set() if self.antes else set(rota.ANTIGOS))
        conta = {"nova": 0, "atualizada": 0, "igual": 0}
        ficam = {n: minhas[n] for n in manter if n in minhas}
        for n, fonte in fontes.items():
            destino, novo = alvo / n, impressao(fonte)
            if not destino.exists():
                conta["nova"] += so_skills([n])
            elif impressao(destino) == novo:
                conta["igual"] += so_skills([n])
                ficam[n] = novo
                continue
            elif n in minhas or n in deste:
                self.retirar(onde, n)
                conta["atualizada"] += so_skills([n])
            else:
                print(f"  Aviso: {onde}/{n} já existia e é sua. Não mexi.")
                continue
            ficam[n] = novo
            if not self.simular:
                shutil.copytree(fonte, destino, ignore=shutil.ignore_patterns("__pycache__"))
        if fontes or ficam:
            conta["igual"] += so_skills(n for n in manter if n in minhas)
            self.diz("skills", f"{onde}: " + ", ".join(f"{q} {e}(s)" for e, q in conta.items() if q))
        sobram = [n for n in sorted(set(minhas) | deste) if n not in ficam and n not in fontes and (alvo / n).is_dir()]
        for n in sobram:
            self.retirar(onde, n, ORIGEM / n if (ORIGEM / n).is_dir() else None)
        if sobram:
            self.diz("retirada", f"{len(sobram)} de {onde}")
        self.instaladas[onde] = ficam
        if not ficam:
            del self.instaladas[onde]
            self.limpar(alvo, alvo.parent)

    def limpar(self, *pastas):
        """Tira as pastas que ficaram vazias, da mais funda para a mais rasa."""
        for p in pastas:
            if not self.simular and p.is_dir() and not any(p.iterdir()):
                p.rmdir()

    def manter(self, novos, feitos):
        """Escreve {arquivo: texto} e tira os que saíram. O que a pessoa editou fica como está. 'feitos' guarda o que é nosso."""
        for alvo in sorted(set(feitos) | set(novos)):
            p, meu = self.raiz / alvo, feitos.get(alvo)
            atual = resumo(ler(p)[0]) if p.exists() else None
            novo = novos.get(alvo)
            if atual and atual != meu and (novo is None or atual != resumo(novo)):
                self.diz("mantido", f"{alvo}, que {'você editou' if meu else 'já existia e é seu'}")
                if novo is None:
                    del feitos[alvo]
                continue
            if novo is None:
                if atual and not self.simular:
                    p.unlink()
                del feitos[alvo]
                self.limpar(p.parent, p.parent.parent)
                continue
            feitos[alvo] = resumo(novo)
            if atual != resumo(novo) and not self.simular:
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_text(novo, encoding="utf-8", newline="\n")

    def por_regras(self, para, engine, fora=()):
        novos, quer = {}, "rules" not in fora
        for ferramenta in para if quer else []:
            for f in sorted(REGRAS.glob("*.md")) if ferramenta in PASTA_REGRAS else []:
                if t := regra(f.read_text(encoding="utf-8"), ferramenta, engine):
                    novos[f"{PASTA_REGRAS[ferramenta]}/game-{re.sub('-(unity|unreal)$', '', f.stem)}.md"] = t
        if "opencode" in para and not {"hooks", "rules"} <= set(fora):
            novos[PLUGIN] = (ORIGEM / "game-maestro/assets/opencode-plugin.js").read_text(encoding="utf-8")
            self.diz("plugin", PLUGIN)
        self.manter(novos, self.regras)
        for ferramenta in para:
            if n := sum(x.startswith(PASTA_REGRAS.get(ferramenta, "-")) for x in novos):
                self.diz("rules", f"{PASTA_REGRAS[ferramenta]}: {n}")

    def por_hooks_agy(self, quer):
        p = self.raiz / ".agents" / "hooks.json"
        try:
            t, fim = ler(p)
            d = json.loads(t) if t.strip() else {}
            tem = "game-skills" in d
        except (ValueError, TypeError):
            print(f"  Aviso: não entendi {self.rel(p)} e não mexi nele.")
            return
        if quer:
            d["game-skills"] = {**hooks_agy(), **({"enabled": d["game-skills"]["enabled"]} if tem and "enabled" in d["game-skills"] else {})}
        elif tem:
            del d["game-skills"]
        else:
            return
        self.texto(p, json.dumps(d, ensure_ascii=False, indent=2) + "\n" if d else "", fim)
        self.limpar(p.parent)

    def por_subagentes(self, para, engine="unity"):
        """Põe os subagentes no formato de cada ferramenta. O que a pessoa editou fica como está: é onde ela troca o modelo."""
        modelos, faltam = modelos_opencode(self.raiz) if "opencode" in para else ({}, set())
        novos, enxuto = {}, config.ler(self.raiz)[0]["team.lean_code"]
        for ferramenta in para:
            tem = set(self.instaladas.get(AGENTES[ferramenta][1], {}))
            for f in sorted(SUBAGENTES.glob("*.md")):
                novos[f"{PASTA_SUB[ferramenta]}/{f.name}"] = subagente(f.read_text(encoding="utf-8"), ferramenta, modelos, obrigatorias(f.stem, engine, tem, enxuto))
        self.manter(novos, self.subagentes)
        for ferramenta in para:
            self.diz("subagentes", f"{PASTA_SUB[ferramenta]}: {len(list(SUBAGENTES.glob('*.md')))}")
        if "opencode" in para:
            print("             modelos no OpenCode: " + ", ".join(modelos.values()))
            if faltam:
                print(f"  Aviso: não achei {', '.join(sorted(faltam))} no seu OpenCode e usei o nome da Anthropic. Confira com 'opencode models' e, se preciso, troque a linha 'model:'.")

    def texto(self, caminho, novo, fim="\n"):
        velho, _ = ler(caminho)
        if novo == velho:
            if caminho.exists():
                self.diz("igual", self.rel(caminho))
            return
        if not novo.strip():
            self.diz("apagado", f"{self.rel(caminho)} (só tinha o que o instalador pôs)")
            if not self.simular:
                caminho.unlink()
            return
        self.diz("alterado" if velho else "criado", self.rel(caminho))
        if not self.simular:
            caminho.parent.mkdir(parents=True, exist_ok=True)
            caminho.write_bytes(novo.replace("\n", fim).encode("utf-8"))

    def instrucao(self, arquivo, engine, onde=None):
        """Põe, troca ou (sem engine) tira o nosso bloco. O resto do arquivo não muda."""
        p = self.raiz / arquivo
        t, fim = ler(p)
        i = t.find(INICIO)
        f = t.find(FIM, i)
        antes, depois = (t[:i], t[f + len(FIM):]) if i >= 0 and f >= 0 else (t, None)
        bloco = ""
        if engine:
            # Com AGENTS.md na pasta, o OpenCode deixa de ler o CLAUDE.md: aponte para ele se há regras da pessoa lá
            regras = ler(self.raiz / "CLAUDE.md")[0]
            if INICIO in regras and FIM in regras:
                regras = regras[: regras.index(INICIO)] + regras[regras.index(FIM) + len(FIM):]
            extra = "\nThe other rules of this project are in `CLAUDE.md`. Read that file too." if arquivo == "AGENTS.md" and regras.strip() else ""
            ficam = [config.PROJETO, config.PESSOA]
            # O Claude Code traz o arquivo sozinho com @, também para os subagentes. Os outros precisam abrir
            traz = "\n".join(f"@{x}" for x in ficam) if arquivo == "CLAUDE.md" else "Read before the first reply: " + " and ".join(f"`{x}`" for x in ficam) + "."
            bloco = BLOCO.replace("CONFIG", traz).replace("ENGINE", engine).replace("PASTA", onde).replace("EXTRA", extra)
        if depois is not None and engine:
            t = antes + bloco.rstrip("\n") + depois
        elif depois is not None:
            t = "\n\n".join(x for x in (antes.rstrip("\n"), depois.strip("\n")) if x) + "\n"
        elif engine:
            t = (t.rstrip("\n") + "\n\n" if t.strip() else "") + bloco
        self.texto(p, t, fim)

    def ajustes(self, por, engine=None, fora=()):
        """O settings.json do Claude Code. Devolve True se o espaço da lista é do instalador."""
        p = self.raiz / ".claude" / "settings.json"
        meu = bool(self.antes.get("ajuste"))
        try:
            t, fim = ler(p)
            d = json.loads(t.lstrip("\ufeff")) if t.strip() else {}
            atual = d.get(AJUSTE, 0)
            regras, ligados = d.get("permissions", {}), d.get("hooks", {})
            if not isinstance(atual, (int, float)) or not all(isinstance(x, list) for x in (*(regras.get(k, []) for k in ("deny", "ask")), *ligados.values())):
                raise ValueError
        except (ValueError, AttributeError):
            print(f"  Aviso: não entendi {self.rel(p)} e não mexi nele. " + (f'Acrescente à mão: "{AJUSTE}": {LISTA}' if por else f'Se quiser, tire "{AJUSTE}" à mão.'))
            return meu
        if por and atual < LISTA:
            d[AJUSTE], meu = LISTA, True
        elif not por and meu and atual == LISTA:
            del d[AJUSTE]
        for k in ("deny", "ask"):
            quer = [f"Edit({g})" for g in hooks.PROTECAO[engine][k]] if por and "rules" not in fora else []
            antes, tem = self.protecao.get(k, []), regras.get(k, [])
            # Se a pessoa apagou uma nossa, ela não volta
            fica = [x for x in tem if x not in antes or x in quer] + [x for x in quer if x not in tem and x not in antes]
            self.protecao[k] = [x for x in quer if x in antes or x not in tem]
            if fica:
                regras[k] = fica
            elif k in regras:
                del regras[k]
        quer = hooks_claude() if por and "hooks" not in fora else {}
        for evento in dict.fromkeys([*ligados, *quer]):
            tem, novo = ligados.get(evento, []), quer.get(evento, [])
            if [x for x in tem if meu_hook(x)] != novo:
                ligados[evento] = [x for x in tem if not meu_hook(x)] + novo
                if not ligados[evento]:
                    del ligados[evento]
        for k, v in (("permissions", regras), ("hooks", ligados)):
            if v:
                d[k] = v
            else:
                d.pop(k, None)
        if d or t:
            self.texto(p, json.dumps(d, ensure_ascii=False, indent=2) + "\n" if d else "", fim)
        return meu and por

    def por_mcp(self, para, quer):
        """Liga os servidores em cada agente. Servidor que a pessoa pôs ou mudou fica como está."""
        for agente, arquivo in MCP.items():
            meus = self.antes.get("mcp", {}).get(arquivo, {})
            novos = quer if agente in para else {}
            if not meus and not novos:
                continue
            p = self.raiz / arquivo
            if agente == "opencode" and not p.exists() and (self.raiz / "opencode.jsonc").exists():
                print("  Aviso: você usa opencode.jsonc, e não mexi nele. Acrescente à mão em \"mcp\": " + "; ".join(f"{n}: {json.dumps(c)}" for n, c in novos.items()))
                continue
            try:
                t, fim = ler(p)
                d = json.loads(t.lstrip("\ufeff")) if t.strip() else {}
                if agente != "opencode":
                    chaves = ["mcpServers"]
                else:
                    chaves = ["mcp", "servers"] if opencode_novo(d) else ["mcp"]
                grupo = d
                for c in chaves:
                    grupo = grupo.setdefault(c, {})
                    if not isinstance(grupo, dict):
                        raise ValueError
            except (ValueError, AttributeError):
                print(f"  Aviso: não entendi {arquivo} e não mexi nele.")
                self.mcp[arquivo] = meus
                continue
            postos = {}
            for n in dict.fromkeys([*meus, *novos]):
                comando = novos.get(n)
                if comando and agente == "agy":
                    # O Antigravity não diz em que pasta abre o servidor, e o app não herda o PATH do terminal: tudo por inteiro
                    comando = [shutil.which(comando[0]) or comando[0], *(str(self.raiz / x) if antes.endswith("-root") else x for antes, x in zip(comando, comando[1:]))]
                espera = ESPERA.get(n, ESPERA_COMUM)
                if not comando:
                    valor = None
                elif agente == "opencode":  # o 1.x lê o formato do 2, mas só aceita o tempo com estes dois iguais e sem "startup"
                    valor = {"type": "local", "command": comando} | ({"timeout": dict.fromkeys(("catalog", "execution"), espera * 1000)} if len(chaves) == 2 else {"enabled": True, "timeout": espera * 1000})
                else:
                    valor = {"command": comando[0], "args": comando[1:]}
                    if agente == "agy":
                        daqui = {k: v for k, v in sorted(os.environ.items()) if DA_MAQUINA.fullmatch(k)} if n == "meshmind" else {}
                        valor |= {"cwd": str(self.raiz), "timeoutSeconds": espera} | ({"env": daqui} if daqui else {})
                if n in grupo and resumo(json.dumps(grupo[n], sort_keys=True)) != meus.get(n):
                    if grupo[n] == valor:
                        postos[n] = resumo(json.dumps(valor, sort_keys=True))
                    else:
                        self.diz("mantido", f"{n} em {arquivo}, que {'você editou' if n in meus else 'já existia e é seu'}")
                elif valor:
                    grupo[n] = valor
                    postos[n] = resumo(json.dumps(valor, sort_keys=True))
                else:
                    grupo.pop(n, None)
            for k in range(len(chaves), 0, -1):  # chave que ficou vazia sai
                pai = d
                for c in chaves[:k - 1]:
                    pai = pai[c]
                if not pai[chaves[k - 1]]:
                    del pai[chaves[k - 1]]
            if postos:
                self.mcp[arquivo] = postos
                if agente == "agy":
                    self.so_nosso = set(d) == {"mcpServers"} and set(d["mcpServers"]) == set(postos)
            if d or t:
                self.texto(p, json.dumps(d, ensure_ascii=False, indent=2) + "\n" if d else "", fim)
                if not d and agente == "agy":
                    self.limpar(p.parent)

    def gitignore(self, por):
        p = self.raiz / ".gitignore"
        t, fim = ler(p)
        if por:
            t = "".join(x for x in t.splitlines(True) if x.strip() not in ANTIGAS)
            faltam = [x for x in IGNORAR + ([MCP_AGY] if self.so_nosso else []) if x not in t.splitlines()]
            if faltam:
                t = (t.rstrip("\n") + "\n\n" if t.strip() else "") + COMENTARIO + "\n" + "\n".join(faltam) + "\n"
        elif any(x in t.splitlines() for x in IGNORAR + ANTIGAS):
            t = "\n".join(x for x in t.splitlines() if x not in (*IGNORAR, *ANTIGAS, MCP_AGY, COMENTARIO)).rstrip("\n") + "\n"
        self.texto(p, t, fim)

    def configurar(self, respostas):
        """Cria os arquivos de configuração que faltam. O que a pessoa já tem não muda."""
        self.config = dict(self.antes.get("config", {}))
        for nome, t in config.textos(respostas).items():
            if not (self.raiz / nome).exists():
                self.config[nome] = resumo(t)
                self.texto(self.raiz / nome, t)
            elif nome == config.PROJETO:  # versão nova traz parte nova, como [agents]. O que já está escrito não muda
                velho, fim = ler(self.raiz / nome)
                if faltam := config.partes_que_faltam(velho, t):
                    intacto = self.config.get(nome) == resumo(velho)
                    self.texto(self.raiz / nome, velho.rstrip("\n") + "\n" + faltam, fim)
                    if intacto:
                        self.config[nome] = resumo(velho.rstrip("\n") + "\n" + faltam)

    def anotar(self, engine, para, pular, ajuste, lista, fora):
        d = {"versao": VERSAO, "engine": engine, "para": para, "pular": pular, "fora": fora, "ajuste": ajuste, "protecao": self.protecao, "mcp": self.mcp, "lista": lista, "config": self.config, "pacotes": self.pacotes, "subagentes": self.subagentes, "regras": self.regras, "skills": self.instaladas}
        self.texto(self.ficha, json.dumps(d, ensure_ascii=False, indent=1) + "\n", ler(self.ficha)[1])


def avisar(engine, fora):
    """Hook roda código no computador da pessoa: diz o que é antes de pôr."""
    if "hooks" not in fora:
        print("""
Hooks: rodam sozinhos no agente, pelo script game-maestro/scripts/hooks.py
  - ao abrir a conversa: mostra a situação do projeto
  - antes de um comando: barra git perigoso nos subagentes; pergunta antes de push --force, de publicar e de gravar arquivo de mais de 50 MB fora do LFS
  - no fim da resposta: refaz o docs/INDEX.md, confere história e planos que mudaram e avisa se um trabalho grande saiu sem outro agente conferir
  Desligue um em [hooks], no .skills-jogo/config.toml, ou todos com --sem-hooks.""")
    if "rules" not in fora:
        p = hooks.PROTECAO[engine]
        print("\nArquivos protegidos de edição pelo texto\n  - nega: " + ", ".join(p["deny"]) + ("\n  - pergunta: " + ", ".join(p["ask"]) if p["ask"] else "") + "\n  Para tirar, com os lembretes por tipo de arquivo: --sem-rules.")


def falar_mcp(i, quer, faltam, vale, para):
    """O que ficou ligado, o que ainda falta no computador, e a primeira partida do MeshMind, que é a demorada."""
    print("\nServidores MCP: " + (", ".join(quer) or "nenhum"))
    if any(n != "meshmind" for n in quer):
        (i.raiz / vale["art.sources"]).mkdir(parents=True, exist_ok=True)
        print(f"  ArtCraft: só lê e grava em {vale['art.sources']}/")
        if any(pathlib.Path(c[0]).is_absolute() for c in quer.values()):
            print("  Aviso: o caminho de um programa do ArtCraft é o deste computador. Se o projeto tem mais gente, ponha o programa no PATH e rode de novo")
    if faltam:
        print(f"  Falta instalar: {', '.join(faltam)}. Baixe em https://getartcraft.com/apps (no Mac, abra o app uma vez) e rode este instalador de novo")
    if "meshmind" in quer:
        print("  MeshMind: baixando o servidor, para ele abrir rápido depois. Pode levar uns minutos...")
        try:
            r = subprocess.run([shutil.which("uvx") or "uvx", *quer["meshmind"][1:-1], "doctor"], capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=600)
            saida = r.stdout + r.stderr
            if r.returncode:
                print(f"  Aviso: o MeshMind não abriu: {saida.strip()[-300:]}")
            else:
                print("  MeshMind: " + ("o servidor está pronto, mas falta o Blender. " + RECADO_BLENDER if '"blender_available": false' in saida else "pronto"))
        except (OSError, subprocess.SubprocessError):
            print("  Aviso: não consegui baixar o servidor agora. Ele baixa sozinho quando o agente abrir")
    if quer:
        print("  Na primeira vez, " + "; ".join(x for x in ("o Claude Code pergunta se pode usar os servidores do projeto: aceite" if "claude" in para else "", "o Antigravity só os liga depois que você confia na pasta (e o arquivo dele guarda o caminho deste computador: em outro, ou se mudar a pasta de lugar, rode este instalador de novo)" if "agy" in para else "") if x) + "." if {"claude", "agy"} & set(para) else "  O OpenCode liga os servidores sozinho ao abrir.")


RECADO_BLENDER = "Instale o Blender 5.2 LTS (https://www.blender.org/download/lts/), ou diga onde ele está na variável BLENDER_BIN"


def perguntar_config(raiz, calado):
    """Só na primeira vez. Parte do BMAD ou do git, se houver."""
    r = config.do_bmad(raiz)
    if "core.user_name" not in r:
        ok, nome = git("config", "user.name")
        r["core.user_name"] = nome if ok else ""
    if calado or (raiz / config.PESSOA).exists():
        return r
    print("\nComo a IA deve trabalhar com você? Dá para mudar depois em .skills-jogo/config.user.toml")
    for chave, texto in (("core.user_name", "Seu nome"), ("core.communication_language", "Idioma das respostas")):
        padrao = r.get(chave, config.CHAVES[chave][0])
        resposta = perguntar(f"  {texto}" + (f" (Enter = {padrao})" if padrao else "") + ": ")
        if resposta is None:
            return r
        r[chave] = resposta or padrao
    niveis = config.CHAVES["core.user_skill_level"][1]
    n = perguntar("  Sua experiência com jogos: 1 iniciante, 2 intermediária, 3 alta (Enter = 2): ")
    if n in ("1", "2", "3"):
        r["core.user_skill_level"] = niveis[int(n) - 1]
    return r


def remover(i, sim):
    deste = {d.name for d in ORIGEM.iterdir()} | set(rota.ANTIGOS)
    presentes = [(o, n) for o in i.pastas() for n in sorted(set(i.instaladas.get(o, {})) or deste) if (i.raiz / o / n).is_dir()]
    if not presentes and not i.base.exists():
        sys.exit(f"Nada para remover: o conjunto não está instalado em {i.raiz}.")
    print(f"Vou tirar de {i.raiz}: {len(presentes)} skills ({", ".join(i.pastas())}), os subagentes, as rules, os hooks, o bloco do CLAUDE.md e do AGENTS.md, os servidores MCP, o que é nosso no settings.json e as linhas do .gitignore.")
    print("Ficam: docs/, CHANGELOG.md, todo o jogo e o que você editou (skills em .skills-jogo/previous).")
    if not i.simular and not sim:
        r = perguntar("Remover? (s/N): ")
        if r is None:
            sys.exit("Erro: sem terminal para confirmar. Acrescente --sim.")
        if r.lower() not in ("s", "sim"):
            sys.exit("Cancelado. Nada foi mudado.")
    for o, n in presentes:
        i.retirar(o, n, ORIGEM / n if (ORIGEM / n).is_dir() else None)
    i.diz("retirada", f"{len(presentes)} skills")
    for arquivo in ("CLAUDE.md", "AGENTS.md"):
        i.instrucao(arquivo, None)
    i.por_subagentes([])
    i.por_regras([], None)
    i.por_hooks_agy(False)
    i.ajustes(False)
    i.por_mcp([], {})
    i.gitignore(False)
    if i.simular:
        print("\nNada foi mudado. Rode sem --simular para remover.")
        return
    for p in (i.base / "biblioteca", i.licencas):
        if p.exists():
            apagar(p)
    for nome, meu in i.antes.get("config", {}).items():
        p = i.raiz / nome
        if p.exists() and resumo(ler(p)[0]) == meu:
            p.unlink()
        elif p.exists():
            i.diz("mantido", f"{nome}, que você editou")
    i.ficha.unlink(missing_ok=True)
    for x in (hooks.ESTADO, hooks.CHAMADOS):
        (i.raiz / x).unlink(missing_ok=True)
    i.limpar(i.base, *(p for o in i.pastas() for p in (i.raiz / o, (i.raiz / o).parent)), i.raiz / ".claude")
    print("\nRemovido. O uv e o Python continuam na sua pasta pessoal.")


def conferir(i):
    """Só lê. Sai com 1 se algo precisa de conserto."""
    ruins = []

    def ver(ok, certo, errado):
        print(f"  [{'ok' if ok else 'falta'}] {certo if ok else errado}")
        if not ok:
            ruins.append(errado)

    if not i.antes:
        if not i.pastas():
            sys.exit(f"O conjunto não está instalado em {i.raiz}.")
        sys.exit("Instalação de antes da versão 1.1.0. Rode o instalador para atualizar.")
    a = i.antes
    print(f"Versão {a.get('versao')}, {a.get('engine')}, para {', '.join(AGENTES[x][0] for x in a['para'])}")
    ver(a.get("versao") == VERSAO, "versão em dia com este instalador", f"este instalador tem a versão {VERSAO}")
    for onde, skills in i.instaladas.items():
        somem = [n for n in skills if not (i.raiz / onde / n).is_dir()]
        ver(not somem, f"{so_skills(skills)} skill(s) em {onde}", f"skills que sumiram de {onde}: {', '.join(somem)}")
        mudadas = [n for n, h in skills.items() if n not in somem and impressao(i.raiz / onde / n) != h]
        if mudadas:
            print(f"  [nota] editadas por você em {onde}: {', '.join(mudadas)}. Ao atualizar, a sua versão vai para .skills-jogo/previous")
    fora = [n for n in pacotes(a["engine"], config.ler(i.raiz)[0]) if n not in a["pular"] and n not in i.pacotes]
    if espera := [n for n in fora if "minimo" in rota.REPOS[n]]:  # não é defeito da instalação
        print("  Esperando versão: " + ", ".join(f"{n}, da {rota.REPOS[n]['minimo']} em diante" for n in espera))
        fora = [n for n in fora if n not in espera]
    sobram = [n for n in i.pacotes if n not in pacotes(a["engine"], config.ler(i.raiz)[0])]
    ver(not sobram, "nenhum pacote que a configuração não libera", f"a configuração não libera mais: {', '.join(sobram)}. Rode o instalador para tirar")
    ver(not fora, f"{len(i.pacotes)} pacotes de outros autores", f"pacotes que faltam: {', '.join(fora)}")
    somem = [s for s in i.subagentes if not (i.raiz / s).is_file()]
    ver(i.subagentes and not somem, f"{len(i.subagentes)} subagentes", f"subagentes que faltam: {', '.join(somem) or 'todos'}")
    fora = a.get("fora", [])
    if "rules" not in fora and set(a["para"]) & set(PASTA_REGRAS):
        somem = [x for x in i.regras if not (i.raiz / x).is_file()]
        ver(i.regras and not somem, f"{sum(x.endswith('.md') for x in i.regras)} rules", f"rules que faltam: {', '.join(somem) or 'todas'}")
    if "hooks" not in fora:
        for x, onde in (("claude", ".claude/settings.json"), ("agy", ".agents/hooks.json"), ("opencode", PLUGIN)):
            if x in a["para"]:
                ver("game-maestro/scripts/hooks.py" in ler(i.raiz / onde)[0] if x == "opencode" else meu_hook(ler(i.raiz / onde)[0]), f"hooks em {onde}", f"os hooks de {onde} sumiram")
        ver(shutil.which("uv"), "uv no terminal, que os hooks usam", "o uv não está no terminal: feche e abra de novo, ou os hooks não rodam")
    for arquivo, nomes in a.get("mcp", {}).items():
        somem = [n for n in nomes if f'"{n}"' not in ler(i.raiz / arquivo)[0]]
        ver(not somem, f"MCP em {arquivo}: {', '.join(nomes)}", f"servidores que sumiram de {arquivo}: {', '.join(somem)}")
    for arquivo in dict.fromkeys(AGENTES[x][2] for x in a["para"]):
        ver(INICIO in ler(i.raiz / arquivo)[0], f"bloco no {arquivo}", f"o bloco do {arquivo} sumiu")
    faltam, erros = [x for x in (config.PROJETO, config.PESSOA) if not (i.raiz / x).is_file()], config.ler(i.raiz)[1]
    ver(not faltam, "arquivos de configuração", f"configuração que falta: {', '.join(faltam)}")
    if erros:
        ver(False, "", "erro na configuração, corrija à mão: " + "; ".join(erros))
    if ruins:
        sys.exit("\nRode o instalador de novo, sem --conferir, para consertar.")
    print("\nTudo certo.")


def main():
    for x in (sys.stdout, sys.stderr):
        x.reconfigure(encoding="utf-8", line_buffering=True)
    p = argparse.ArgumentParser(prog="instalar", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("pasta", nargs="?", default=".", help="pasta do jogo (padrão: a atual)")
    p.add_argument("--engine", choices=["unity", "unreal"], help="só é preciso em pasta nova")
    p.add_argument("--para", type=agentes, metavar="AGENTES", help="claude, opencode, agy ou todos, separados por vírgula")
    m = p.add_mutually_exclusive_group()
    m.add_argument("--sem-parceiras", action="store_true", help="não baixa as skills de outros autores")
    m.add_argument("--com-parceiras", action="store_true", help="baixa todas, mesmo as deixadas de fora antes")
    m.add_argument("--pular", nargs="+", metavar="PACOTE", help="deixa de fora estes pacotes de outros autores")
    m = p.add_mutually_exclusive_group()
    m.add_argument("--conferir", action="store_true", help="diz se a instalação está certa, sem mudar nada")
    m.add_argument("--remover", action="store_true", help="desfaz a instalação; docs/ e o jogo ficam")
    m.add_argument("--parceiras", action="store_true", help="lista as skills de outros autores, uma por uma, e sai")
    for x, faz in (("hooks", "o que roda sozinho: situação, git, publicação e conferência"), ("rules", "os lembretes por tipo de arquivo e os arquivos protegidos"), ("mcp", "os servidores MCP do MeshMind e do ArtCraft")):
        m = p.add_mutually_exclusive_group()
        m.add_argument(f"--sem-{x}", dest=x, action="store_false", default=None, help=f"não põe {faz}")
        m.add_argument(f"--com-{x}", dest=x, action="store_true", default=None, help="volta a pôr" )
    p.add_argument("--simular", action="store_true", help="mostra o que faria, sem mudar nada")
    p.add_argument("--sim", action="store_true", help="não pergunta nada: usa as escolhas padrão")
    p.add_argument("--version", action="version", version=VERSAO)
    a = p.parse_args()

    pedida = pathlib.Path(a.pasta).expanduser().resolve()
    if not ORIGEM.is_dir():
        sys.exit("Erro: a pasta 'skills' precisa estar ao lado do instalador. Extraia o zip inteiro.")
    if pedida == AQUI or AQUI.is_relative_to(pedida / ".claude"):
        sys.exit("Erro: indique a pasta do jogo, não a do instalador.")
    if pedida == pathlib.Path.home():
        sys.exit("Erro: vá para a pasta do jogo ou indique-a. Esta é a sua pasta pessoal.")
    if pedida.exists() and not pedida.is_dir():
        sys.exit(f"Erro: {pedida} é um arquivo.")
    ja = (pedida / ".skills-jogo").is_dir() or any((pedida / d / "skills" / n).is_dir() for d in (".claude", ".agents") for n in MAESTROS)
    raiz = pedida if ja or a.engine or not pedida.is_dir() else achar_projeto(pedida) or pedida
    i = Instalador(raiz, a.simular)
    if a.conferir:
        return conferir(i)
    if a.remover:
        return remover(i, a.sim)

    achada = detectar(raiz) if raiz.is_dir() else None
    if achada and a.engine and achada != a.engine:
        sys.exit(f"Erro: a pasta é de um projeto {achada}, mas você pediu {a.engine}.")
    engine = achada or a.engine or i.antes.get("engine")
    if not engine:
        n = escolher(f"Não achei projeto Unity nem Unreal em {raiz}. Se é um jogo novo, qual engine?", ["Unity", "Unreal"])
        if n is None:
            sys.exit(f"Erro: não achei projeto Unity nem Unreal em {raiz}.\nSe a pasta é de um jogo novo, acrescente --engine unity ou --engine unreal.")
        engine = ["unity", "unreal"][n]
    if a.parceiras:
        rota.parceiras(argparse.Namespace(grupos=[engine], nomes=True))
        print(COMO)
        return
    if a.pular and (erradas := set(a.pular) - set(pacotes(engine))):
        sys.exit(f"Erro: não conheço {', '.join(sorted(erradas))}. Os pacotes são: {', '.join(pacotes(engine))}")

    de = i.antes.get("versao")
    print(f"Projeto {engine} em {raiz}" + ("  (simulação)" if a.simular else ""))
    calado = a.sim or a.simular
    para = a.para or i.antes.get("para") or escolher_agentes(raiz, calado)
    if a.sem_parceiras:
        pular = pacotes(engine)
    elif a.pular or a.com_parceiras:
        pular = a.pular or []
    elif "pular" in i.antes:
        pular = i.antes["pular"]
    else:
        pular = escolher_pacotes(engine, calado)
    livres = pacotes(engine, config.ler(raiz)[0])
    pular = [n for n in pular if n in livres or n in (a.pular or [])]  # o que a configuração não libera ninguém escolheu deixar de fora
    baixa = [n for n in livres if n not in pular]
    if baixa and not shutil.which("git"):
        sys.exit("Erro: o git não está instalado. Instale-o (https://git-scm.com/downloads) ou use --sem-parceiras.")

    print(f"\nVersão {de + ' -> ' if de and de != VERSAO else ''}{VERSAO}, para {', '.join(AGENTES[x][0] for x in para)}")
    nomes = para_engine(sorted(d.name for d in ORIGEM.iterdir() if (d / "SKILL.md").exists()), engine)
    vale, erros = config.ler(raiz)
    lista = vale["skills.list"]
    for e in erros:
        print(f"  Aviso: ignorei {e}")
    fora = [x for x in ("hooks", "rules", "mcp") if (getattr(a, x) is False) or (getattr(a, x) is None and x in i.antes.get("fora", []))]
    if set(para) & set(PASTA_REGRAS):
        avisar(engine, fora)
    respostas = perguntar_config(raiz, calado)
    destinos = {AGENTES[x][1]: AGENTES[x][2] for x in para}

    with tempfile.TemporaryDirectory(prefix="sj-", ignore_cleanup_errors=True) as tmp:
        print("\n1. Baixar as skills de outros autores")
        for n in [n for n in i.pacotes if n not in baixa]:
            del i.pacotes[n]
            if not i.simular:
                (i.licencas / f"{n}.txt").unlink(missing_ok=True)
        fontes, manter, falhou = i.parceiras(baixa, engine, destinos, pathlib.Path(tmp), lista, vale["skills.partners"] == "checked")
        if pular:
            print(f"  de fora    {', '.join(pular)}")
        if "som-elevenlabs" in pular:
            print("  Aviso: som-elevenlabs está liberado na configuração, mas ficou de fora. Para trazer: --com-parceiras")
        elif "som-elevenlabs" not in baixa:
            print('  desligado  som-elevenlabs: gera som com IA. Para trazer, generative = "yes" em [audio], no config.toml')

        print("\n2. Pôr nas pastas dos agentes")
        todas = {n: ORIGEM / n for n in nomes} | fontes
        if lista == "short":
            todas = encurtar(todas, pathlib.Path(tmp) / "curtas")
        for onde in dict.fromkeys([*destinos, *i.pastas()]):
            if onde in destinos:
                i.copiar(onde, todas, manter)
            else:
                i.copiar(onde, {})

    print("\n3. Projeto")
    i.por_subagentes(para, engine)
    for onde, arquivo in dict.fromkeys(v[1:] for v in AGENTES.values()):
        i.instrucao(arquivo, engine if onde in destinos else None, onde)
    i.por_regras(para, engine, fora)
    i.por_hooks_agy("agy" in para and "hooks" not in fora)
    ajuste = i.ajustes("claude" in para, engine, fora)
    i.limpar(raiz / ".claude", i.licencas)
    i.configurar(respostas)
    quer, faltam = servidores(vale, i.pacotes.get(MESHMIND, {}).get("commit")) if "mcp" not in fora else ({}, [])
    i.por_mcp(para, quer)
    i.gitignore(True)
    i.anotar(engine, para, pular, ajuste, lista, fora)
    if (i.base / "biblioteca").exists() and not a.simular:
        apagar(i.base / "biblioteca")  # versões antigas guardavam as parceiras aqui

    if a.simular:
        print("\nNada foi mudado. Rode sem --simular para instalar.")
        return
    if not achada:
        pedido = "Quero começar um jogo novo. Por onde começo?"
    elif (raiz / "docs" / "STATUS.md").exists():
        pedido = "Retoma o jogo. Qual é o próximo passo?"
    else:
        pedido = "Esse projeto já está começado. Adota ele para as skills."
    print(f'\nPronto. Abra {" ou ".join(AGENTES[x][0] for x in para)} em {raiz} e diga:\n  "{pedido}"')
    onde = next(iter(destinos))
    total = [c for n in i.instaladas.get(onde, {}) if (c := rota.cabecalho(raiz / onde / n / "SKILL.md", na_lista=True))]
    print(f"São {len(total)} skills. Chame qualquer uma pelo nome, como /gd-idea, ou só peça o que quer.")
    tokens = round(sum(len(n) + len(d) for n, d in total) / 3500)
    print(f"A lista de nomes e descrições usa cerca de {tokens} mil tokens por conversa." + ('' if lista == "short" else ' Para diminuir, ponha list = "short" em .skills-jogo/config.toml e rode de novo.'))
    if quer or faltam:
        falar_mcp(i, quer, faltam, vale, para)
    print("Idioma, tamanho das respostas e regras de código: .skills-jogo/config.toml (projeto) e config.user.toml (só você).")
    print("Os subagentes usam Haiku para pesquisar, Opus para planejar e Sonnet para programar" + (" (no Antigravity, os níveis flash e pro)." if "agy" in para else "."))
    print("Se já estava aberto, feche e abra de novo para ele ver as skills.")
    if achada:
        print('Para ligar o agente ao editor, peça: "Confere se o meu ambiente está pronto para este jogo."')
    if falhou:
        sys.exit("\nAviso: alguma skill de outro autor não foi baixada (veja o passo 1). Rode o instalador de novo para tentar outra vez.")


if __name__ == "__main__":
    main()
