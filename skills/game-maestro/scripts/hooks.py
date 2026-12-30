#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""O que o Claude Code e o Antigravity rodam sozinhos. O instalador liga; ninguém precisa chamar à mão.

  hooks.py start    ao abrir, retomar ou compactar a conversa: mostra a situação do projeto
  hooks.py guard    antes de um comando: git perigoso, publicação e, no Antigravity, arquivos protegidos
  hooks.py finish   no fim da resposta: refaz o índice e confere história e planos que mudaram

  --tool claude ou agy    muda o formato da entrada e da saída

Cada parte se desliga em [hooks], no .skills-jogo/config.toml. Se algo falha aqui dentro, o trabalho segue:
isto ajuda a lembrar, não é uma trava de segurança.
"""
import argparse
import contextlib
import fnmatch
import io
import json
import pathlib
import re
import shlex
import subprocess
import sys

sys.dont_write_bytecode = True
import config  # noqa: E402
import docs as indice  # noqa: E402
import project  # noqa: E402

AQUI = pathlib.Path(__file__).resolve()
RAIZ = AQUI.parents[4]  # RAIZ/.claude/skills/game-maestro/scripts/hooks.py
ESTADO = ".skills-jogo/state.json"
TETO = 4000  # letras da situação no contexto
# Formato do .gitignore, o mesmo das permissões do Claude Code
SEGREDOS = [".env", ".env.local", "*.keystore", "*.jks", "*.p12"]
PROTECAO = {
    "unity": {"deny": ["*.meta", "**/Library/**", *SEGREDOS], "ask": ["*.unity", "*.prefab", "*.asset"]},
    "unreal": {"deny": ["*.uasset", "*.umap", "**/Intermediate/**", "**/DerivedDataCache/**", *SEGREDOS], "ask": []},
}
# Vários subagentes dividem a mesma pasta: um destes apaga ou mistura o trabalho dos outros
GIT_SO_DO_COORDENADOR = {"stash", "reset", "checkout", "switch", "restore", "clean", "commit", "rebase", "merge", "pull", "push", "cherry-pick", "revert"}


def comandos(texto):
    """As partes de um comando do terminal, cada uma como lista de palavras. Texto entre aspas não vira comando."""
    texto = texto.replace("\\\n", " ")
    try:
        x = shlex.shlex(texto, posix=True, punctuation_chars=";&|()`\n")
        x.whitespace, x.commenters = " \t\r", ""
        partes, atual = [], []
        for p in x:
            if p and set(p) <= set(";&|()`\n"):
                partes.append(atual)
                atual = []
            else:
                atual.append(p)
        partes.append(atual)
    except ValueError:  # aspas soltas, como as de um texto em heredoc
        partes = [p.split() for p in re.split(r"[;&|()`\n]+", texto)]
    for p in partes:
        while p and re.match(r"\w+=|(sudo|command|time|env|nohup)$", p[0]):
            p = p[1:]
        if not p:
            continue
        yield p
        if re.fullmatch(r"(ba|z|da)?sh|pwsh|powershell", nome(p[0])):
            for i, op in enumerate(p[:-1]):
                if re.fullmatch(r"-\w*c|-Command", op):
                    yield from comandos(p[i + 1])


def nome(p):
    return re.sub(r"\.exe$", "", re.split(r"[\\/]", p)[-1].lower())


def do_git(p):
    """(subcomando, o resto) de uma chamada do git, ou (None, [])."""
    if nome(p[0]) != "git":
        return None, []
    r = p[1:]
    while r and r[0].startswith("-"):
        r = r[2:] if r[0] in ("-C", "-c", "--git-dir", "--work-tree", "--namespace") else r[1:]
    return (r[0], r[1:]) if r else (None, [])


def julgar(texto, subagente, vale):
    """(deny ou ask, motivo) para um comando do terminal, ou None."""
    pergunta = None
    for p in comandos(texto):
        sub, resto = do_git(p)
        if sub and subagente and vale["hooks.git"] and sub in GIT_SO_DO_COORDENADOR and not (sub == "stash" and resto[:1] in (["list"], ["show"])):
            return "deny", f"Subagents do not run 'git {sub}': others work in this same folder and it would erase or mix their changes. Finish your part and report; the coordinator handles git."
        if sub == "push":
            forca = [x for x in resto if x in ("-f", "--mirror") or x.startswith(("--force", "+")) or re.fullmatch(r"-[a-z]*f[a-z]*", x)]
            versao = [x for x in resto if x in ("--tags", "--follow-tags") or re.fullmatch(r"(refs/tags/)?v?\d+(\.\d+)+\S*", x)]
            if forca and vale["hooks.git"]:
                pergunta = pergunta or ("ask", "This push rewrites the history on the server and can erase other people's commits.")
            elif versao and vale["hooks.publish"]:
                pergunta = pergunta or ("ask", "This push sends a version tag, which may publish the game.")
        juntas = " ".join(p).lower()
        publica = (nome(p[0]) == "gh" and p[1:2] == ["release"] and p[2:3] and p[2] in ("create", "edit", "upload", "delete")
                   or nome(p[0]).startswith("steamcmd") and "app_build" in juntas or nome(p[0]) == "butler" and p[1:2] == ["push"]
                   or nome(p[0]).startswith("buildpatchtool"))
        if publica and vale["hooks.publish"]:
            pergunta = pergunta or ("ask", "This publishes a version. Has the release round passed, and did the user ask for it?")
    return pergunta


def protegido(caminho, engine):
    """O mesmo que as permissões do Claude Code fazem, para quem não as tem."""
    c = caminho.replace("\\", "/")
    for decisao in ("deny", "ask"):
        for g in PROTECAO[engine][decisao]:
            if f"/{g.strip('*/')}/" in f"/{c}" if "/" in g else fnmatch.fnmatch(c.rsplit("/", 1)[-1], g):
                return decisao, f"{g} is protected. " + ("It breaks when edited as text, is generated or holds a secret." if decisao == "deny" else "Change it through the editor. As text, a reference can break without any error.")
    return None


def fotografar():
    """{arquivo: marca} do que o fim da resposta confere."""
    f = {}
    d = RAIZ / "docs"
    pastas = [(d / "design/story", "story"), *((p, "plan") for p in d.glob("versions/*/plans"))]
    for pasta, tipo in pastas:
        for x in pasta.rglob("*") if pasta.is_dir() else []:
            if x.is_file() and x.suffix in (".md", ".csv"):
                s = x.stat()
                f[x.relative_to(RAIZ).as_posix()] = [tipo, s.st_mtime_ns, s.st_size]
    return f


def lembrar(foto):
    p = RAIZ / ESTADO
    if p.parent.is_dir():
        p.write_text(json.dumps({"seen": foto}), encoding="utf-8")


def conferir(mudou):
    """Os erros dos conferidores para o que mudou desde a última vez."""
    skills, cmds = AQUI.parents[2], []
    h = RAIZ / "docs/design/story"
    if any(t == "story" for t, *_ in mudou.values()) and (h / "story.md").exists():
        cmds.append(["gd-story/scripts/story.py", "check", "--root", str(RAIZ)])
        if (h / "bible.md").exists() and any(h.glob("**/scenes/*.md")):
            cmds.append(["gd-story/scripts/book.py", "check", "--root", str(RAIZ)])
        if any(h.glob("**/lines.csv")):
            cmds.append(["gd-dialogue/scripts/lines.py", "check", "--root", str(RAIZ)])
    if planos := [str(RAIZ / f) for f, (t, *_) in mudou.items() if t == "plan"]:
        cmds.append(["game-maestro/scripts/plan.py", "check", *planos])
    ruins = []
    for c in cmds:
        r = subprocess.run([sys.executable, "-B", str(skills / c[0]), *c[1:]], capture_output=True, text=True, encoding="utf-8", timeout=25, cwd=RAIZ)
        if r.returncode:
            linhas = [x for x in (r.stdout + r.stderr).splitlines() if x.strip()]
            ruins.append(f"{pathlib.Path(c[0]).name}:\n" + "\n".join(linhas[:8]) + (f"\n(+{len(linhas) - 8})" if len(linhas) > 8 else ""))
    return "\n\n".join(ruins)


def comecar(e, vale):
    lembrar(fotografar())
    if not vale["hooks.resume"] or not (RAIZ / "docs/STATUS.md").exists():
        return None
    s = io.StringIO()
    with contextlib.redirect_stdout(s):
        try:
            project.situacao(None, RAIZ)
        except SystemExit as x:
            print(x)
    t = s.getvalue().strip()
    return "Project status, already up to date (project.py status). Use it when the user wants to go on with the game; do not recite it.\n\n" + (t if len(t) <= TETO else t[:TETO] + "\n(cut: run project.py status)")


def vigiar(e, vale, agy):
    chamada = e.get("toolCall", {})
    args = chamada.get("args", {}) if agy else e.get("tool_input", {})
    if agy and chamada.get("name") in ("write_file", "edit_file"):
        ficha = json.loads((RAIZ / ".skills-jogo/install.json").read_text(encoding="utf-8"))
        return protegido(str(args.get("Path", "")), ficha["engine"]) if "rules" not in ficha.get("fora", []) else None
    texto = str(args.get("CommandLine" if agy else "command", ""))
    sub = e.get("conversationId") != e.get("rootConversationId") if agy else str(e.get("agent_type", "")).startswith("game-")
    r = julgar(texto, sub, vale)
    if not r and vale["hooks.index"] and any(do_git(p)[0] in ("add", "commit") for p in comandos(texto)):
        indice.gravar(RAIZ)  # para o índice ir no mesmo commit que o documento
    return r


def terminar(e, vale, agy):
    if vale["hooks.index"] and (RAIZ / "docs/STATUS.md").exists():
        indice.gravar(RAIZ)
    foto = fotografar()
    try:
        antes = json.loads((RAIZ / ESTADO).read_text(encoding="utf-8"))["seen"]
    except (OSError, ValueError, KeyError):
        antes = {}
    if foto == antes:
        return None
    lembrar(foto)  # avisa uma vez por mudança: não prende a conversa até tudo passar
    if not vale["hooks.check"] or e.get("continuationActive" if agy else "stop_hook_active"):
        return None
    return conferir({f: m for f, m in foto.items() if antes.get(f) != m})


def main():
    for x in (sys.stdin, sys.stdout, sys.stderr):
        x.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("quando", choices=["start", "guard", "finish"])
    p.add_argument("--tool", choices=["claude", "agy"], default="claude")
    a = p.parse_args()
    e = json.loads(sys.stdin.read() or "{}")
    agy, vale, saida = a.tool == "agy", config.ler(RAIZ)[0], None
    if a.quando == "start":
        if t := comecar(e, vale):
            saida = {"injectSteps": [{"systemMessage": {"systemMessage": t}}]} if agy else {"hookSpecificOutput": {"hookEventName": "SessionStart", "additionalContext": t}}
    elif a.quando == "guard":
        if r := vigiar(e, vale, agy):
            saida = {"decision": r[0], "reason": r[1]} if agy else {"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": r[0], "permissionDecisionReason": r[1]}}
    elif t := terminar(e, vale, agy):
        saida = {"decision": "continue" if agy else "block", "reason": "The checkers found problems in what changed. Fix what is an error of this work. If something is unfinished on purpose or needs the user's choice, say so and stop.\n\n" + t}
    if saida:
        print(json.dumps(saida, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except Exception as x:  # um defeito aqui não pode parar o trabalho de ninguém
        print(f"hooks.py: {type(x).__name__}: {x}", file=sys.stderr)
