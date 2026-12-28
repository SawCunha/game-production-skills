#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Refaz os arquivos .skill a partir da pasta skills/. Rode depois de editar qualquer skill:

  uv run empacotar.py

Gera pacotes-skill/<nome>.skill (uma skill cada) e claude-web/jogo-maestro.skill (todas em uma, para o Claude web).
"""
import pathlib, re, shutil, tempfile, zipfile

RAIZ = pathlib.Path(__file__).resolve().parent
S = RAIZ / "skills"


def zipar(pasta, destino):
    destino.parent.mkdir(exist_ok=True)
    with zipfile.ZipFile(destino, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(pasta.rglob("*")):
            if f.is_file() and "__pycache__" not in f.parts:
                # data fixa: o arquivo só muda no git quando o conteúdo muda
                info = zipfile.ZipInfo(f"{pasta.name}/{f.relative_to(pasta).as_posix()}", (2026, 1, 1, 0, 0, 0))
                info.compress_type = zipfile.ZIP_DEFLATED
                info.external_attr = 0o644 << 16
                z.writestr(info, f.read_bytes())


tmp = tempfile.TemporaryDirectory()
O = pathlib.Path(tmp.name) / "jogo-maestro"
(O / "guias").mkdir(parents=True)
G=[('Ideia e design','gd-'),('Conduzir o projeto','jogo-'),('Editor da Unity','unity-'),('Editor da Unreal','unreal-'),('Código','codigo-'),('Arte 2D','arte-'),('Gráficos','grafico-'),('VR e RA','xr-'),('Lojas','loja-')]
linhas={}
for d in sorted(S.iterdir()):
    if not d.is_dir(): continue
    shutil.copytree(d,O/'guias'/d.name,ignore=shutil.ignore_patterns('__pycache__'))
    p=O/'guias'/d.name/'SKILL.md'; p.rename(p.with_name('GUIA.md'))
    m=re.search(r'\*\*Objetivo único:\*\*\s*(.+)',(S/d.name/'SKILL.md').read_text(encoding='utf-8')); assert m,d.name
    linhas[d.name]=re.split(r'(?<=[a-zé)`])\. ',m[1])[0].rstrip('.')
tab='';u=set()
for t,pre in G:
    ns=[n for n in linhas if n.startswith(pre)]; u|=set(ns)
    tab+=f'\n### {t}\n\n'+''.join(f'- `{n}`: {linhas[n]}\n' for n in ns)
assert u==set(linhas),set(linhas)-u
txt=f'''---
name: jogo-maestro
description: Desenvolve um jogo completo na Unity ou na Unreal, com {len(linhas)} guias dentro, um por assunto. Use para qualquer trabalho de jogo, mesmo sem citarem a skill, como ideia de jogo e "já existe um jogo assim?", game design, mecânica, balanceamento, economia, história, fases, playtest, editor da Unity ou da Unreal, código C# ou C++ de jogo, testes, desempenho, arte 2D, DLSS, FSR, DirectX 12, Vulkan, VR, RA e publicação na Steam, Epic ou Xbox. Use também para "por onde começo", "próximo passo", retomar, adotar ou encerrar um projeto de jogo. Não use para só conversar sobre jogos que a pessoa joga.
---

# Maestro do jogo, com todos os guias

**Objetivo único:** escolher o guia certo para o pedido e seguir esse guia.

## Como usar

1. Ache o assunto na lista abaixo.
2. Leia `guias/NOME/GUIA.md` e siga. **Um guia por vez**, dois no máximo. Ler vários gasta contexto e mistura instruções.
3. Pedido de projeto inteiro, "por onde começo" ou "próximo passo": leia `guias/jogo-maestro/GUIA.md`, que tem as fases e as trilhas.
4. Ideia nova de jogo: comece em `guias/gd-ideia/GUIA.md`.

Quando um guia cita outra skill deste conjunto, como `gd-conceito`, ela é o guia de mesmo nome aqui dentro. Não procure na lista de skills instaladas.

**Caminhos.** `references/` e `scripts/` dentro de um guia ficam na pasta daquele guia, e `../outro-guia/` é a pasta ao lado. Rode os scripts com o caminho completo, a partir da pasta do jogo:

```bash
uv run PASTA_DESTA_SKILL/guias/gd-ideia/scripts/buscar_jogos.py "lose on purpose"
```

Sem `uv`, `python3` serve para todos, menos `arte-importar-2d/scripts/folha.py`, que precisa do Pillow.

## O que muda fora do computador do usuário

- **O editor não está aqui.** Não diga que montou, testou ou compilou algo na Unity ou na Unreal. Entregue o passo a passo, com menus e valores, e os arquivos prontos, dizendo em que pasta do projeto cada um entra.
- **Os arquivos desta conversa não seguem para a próxima.** Ao terminar uma etapa, entregue a pasta `docs/` em um arquivo só e lembre o usuário de guardá-la. Ao retomar, peça essa pasta, se não estiver anexada nem no Projeto.
- **As skills parceiras** (código de terceiros) são baixadas pelo instalador no computador. Aqui, siga com o guia e a pesquisa na web, sem tentar instalar.
- **Site recusado pelo terminal** se consulta com a busca da web. Fonte que não abriu é "não consegui olhar", nunca "não existe".

## Guias
{tab}'''
(O/'SKILL.md').write_text(txt,encoding='utf-8')
zipar(O, RAIZ / "claude-web" / "jogo-maestro.skill")
for velho in (RAIZ / "pacotes-skill").glob("*.skill"):
    velho.unlink()
for d in sorted(S.iterdir()):
    if d.is_dir():
        zipar(d, RAIZ / "pacotes-skill" / f"{d.name}.skill")
tmp.cleanup()
print(f"{len(linhas)} skills empacotadas")
