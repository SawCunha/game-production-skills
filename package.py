#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Gera os arquivos de uma versão na pasta dist/. O GitHub Actions roda isto ao publicar.

  uv run package.py

  dist/skills-jogo.zip e .tar.gz    o conjunto inteiro, com o instalador
  dist/game-maestro.skill           todas as skills em uma, para o Claude na web
  dist/separate-skills.zip         um .skill para cada
  dist/NOTES.md                     o trecho desta versão no CHANGELOG.md
  dist/SHA256SUMS                   para conferir o que foi baixado

Erra se VERSION não tem trecho no CHANGELOG.md.
"""
import hashlib, io, pathlib, re, shutil, tarfile, tempfile, zipfile

RAIZ = pathlib.Path(__file__).resolve().parent
S = RAIZ / "skills"
DIST = RAIZ / "dist"
VERSAO = (RAIZ / "VERSION").read_text(encoding="utf-8").strip()
CONTEUDO = ["README.md", "CHANGELOG.md", "VERSION", "install.sh", "install.ps1", "install.py", ".claude-plugin", "docs", "agents", "rules", "skills"]

if not re.fullmatch(r"\d+\.\d+\.\d+", VERSAO):
    raise SystemExit(f"Erro: VERSION precisa ser como 1.2.0, não '{VERSAO}'.")
m = re.search(rf"^## {re.escape(VERSAO)}\b.*?\n(.*?)(?=^## |\Z)", (RAIZ / "CHANGELOG.md").read_text(encoding="utf-8"), re.M | re.S)
if not m or not m[1].strip():
    raise SystemExit(f"Erro: escreva o que mudou na {VERSAO} no CHANGELOG.md, em '## {VERSAO}'.")
if DIST.exists():
    shutil.rmtree(DIST)
DIST.mkdir()
(DIST / "NOTES.md").write_text(m[1].strip() + "\n", encoding="utf-8")


def arquivos():
    for nome in CONTEUDO:
        p = RAIZ / nome
        for f in sorted(p.rglob("*")) if p.is_dir() else [p]:
            if nome == "docs" and f.suffix != ".md":
                continue  # o site: página, fontes e imagens não vão para o projeto de ninguém
            if f.is_file() and "__pycache__" not in f.parts:
                yield f, f"skills-jogo-{VERSAO}/{f.relative_to(RAIZ).as_posix()}"


with zipfile.ZipFile(DIST / "skills-jogo.zip", "w", zipfile.ZIP_DEFLATED) as z, tarfile.open(DIST / "skills-jogo.tar.gz", "w:gz") as g:
    for f, nome in arquivos():
        dados, modo = f.read_bytes(), 0o755 if f.suffix == ".sh" else 0o644
        info = zipfile.ZipInfo(nome, (2026, 1, 1, 0, 0, 0))
        info.compress_type, info.external_attr = zipfile.ZIP_DEFLATED, modo << 16
        z.writestr(info, dados)
        item = tarfile.TarInfo(nome)
        item.size, item.mode = len(dados), modo
        g.addfile(item, io.BytesIO(dados))


def zipar(pasta, destino):
    with zipfile.ZipFile(destino, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(pasta.rglob("*")):
            if f.is_file() and "__pycache__" not in f.parts:
                info = zipfile.ZipInfo(f"{pasta.name}/{f.relative_to(pasta).as_posix()}", (2026, 1, 1, 0, 0, 0))
                info.compress_type = zipfile.ZIP_DEFLATED
                info.external_attr = 0o644 << 16
                z.writestr(info, f.read_bytes())


tmp = tempfile.TemporaryDirectory()
O = pathlib.Path(tmp.name) / "game-maestro"
(O / "guides").mkdir(parents=True)
G=[('Idea and design','gd-'),('Conducting the project','game-'),('Unity editor','unity-'),('Unreal editor','unreal-'),('Code','code-'),('2D art','art-'),('Graphics','graphics-'),('VR and AR','xr-'),('Stores','store-'),('Sound','audio-')]
linhas={}
for d in sorted(S.iterdir()):
    if not d.is_dir(): continue
    shutil.copytree(d,O/'guides'/d.name,ignore=shutil.ignore_patterns('__pycache__'))
    p=O/'guides'/d.name/'SKILL.md'; p.rename(p.with_name('GUIDE.md'))
    m=re.search(r'\*\*Single goal:\*\*\s*(.+)',(S/d.name/'SKILL.md').read_text(encoding='utf-8')); assert m,d.name
    linhas[d.name]=re.split(r'(?<=[a-z)`])\. ',m[1])[0].rstrip('.')
tab='';u=set()
for t,pre in G:
    ns=[n for n in linhas if n.startswith(pre)]; u|=set(ns)
    tab+=f'\n### {t}\n\n'+''.join(f'- `{n}`: {linhas[n]}\n' for n in ns)
assert u==set(linhas),set(linhas)-u
txt=f'''---
name: game-maestro
description: Develops a complete Unity or Unreal game, with {len(linhas)} guides inside, one per subject. Use for any game development work, in any language, even if the skill is not mentioned, such as a game idea and whether a game like it exists, game design, mechanics, balancing, economy, story, levels, playtests, the Unity or Unreal editor, C# or C++ game code, tests, performance, 2D art, DLSS, FSR, DirectX 12, Vulkan, VR, AR and publishing on Steam, Epic or Xbox. Also use when the user asks where to start or what comes next, or wants to resume, adopt or close a game project. Not for chatting about games the person plays.
---

# Game conductor, with every guide

**Single goal:** choose the right guide for the request and follow it.

Reply and write project documents in the user's language, unless the project has `.skills-jogo/config.toml`. Script commands, file names in `docs/`, frontmatter keys and states are always in English.

## How to use

1. Find the subject in the list below.
2. Read `guides/NAME/GUIDE.md` and follow it. **One guide at a time**, two at most. Reading several spends context and mixes instructions.
3. For a whole project, "where do I start" or "next step": read `guides/game-maestro/GUIDE.md`, which has the phases and tracks.
4. For a new game idea: start with `guides/gd-idea/GUIDE.md`.

When a guide mentions another skill of this set, such as `gd-concept`, it means the guide of the same name in here. Do not look for it in the list of installed skills.

**Paths.** `references/` and `scripts/` inside a guide are in that guide's folder, and `../other-guide/` is the folder beside it. Run scripts with the full path, from the game's folder:

```bash
uv run THIS_SKILL_FOLDER/guides/gd-idea/scripts/search_games.py "lose on purpose"
```

Without `uv`, `python3` works for all except `art-import-2d/scripts/sheet.py`, which needs Pillow.

## What changes away from the user's computer

- **The editor is not here.** Do not say anything was built, tested or compiled in Unity or Unreal. Deliver the step-by-step, with menus and values, and the finished files, saying which project folder each goes into.
- **Files from this conversation do not carry over to the next.** At the end of a stage, deliver the `docs/` folder as a single file and remind the user to keep it. When resuming, ask for that folder if it is not attached or in the Project.
- **Subagents** may not exist here. Without a tool to call them, play the roles in sequence: research, plan file, code and review (`guides/game-maestro/references/team.md`).
- **Partner skills** (third-party code) are downloaded by the installer on the computer. Here, use the guide and web research, without trying to install.
- **A site refused by the terminal** is consulted through web search. A source that did not open is "could not look", never "does not exist".

## Guides
{tab}'''
(O/'SKILL.md').write_text(txt,encoding='utf-8')
zipar(O, DIST / "game-maestro.skill")
with zipfile.ZipFile(DIST / "separate-skills.zip", "w", zipfile.ZIP_STORED) as z:
    for d in sorted(S.iterdir()):
        if d.is_dir():
            solta = pathlib.Path(tmp.name) / f"{d.name}.skill"
            zipar(d, solta)
            z.write(solta, solta.name)
tmp.cleanup()
prontos = sorted(p for p in DIST.iterdir() if p.name != "NOTES.md")
(DIST / "SHA256SUMS").write_text("".join(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}\n" for p in prontos), encoding="utf-8", newline="\n")
print(f"Versão {VERSAO}: {len(linhas)} skills")
for p in prontos:
    print(f"  {p.name}  {p.stat().st_size // 1024} KB")
