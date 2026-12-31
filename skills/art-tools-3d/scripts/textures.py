#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Leva as cores do jogo para os programas de arte e pinta a textura de modelos prontos, com o TextureCraft.

  uv run textures.py palette --root .                        docs/design/art.md ou palette.json -> art/palette.gpl (Krita, GIMP, Inkscape)
  uv run textures.py paint carro.glb --base "Mão Dupla" --state used --root .
  uv run textures.py paint carro.glb --base "#2c94c6" --state wrecked --hard --engine unity-urp --out texturas

A cor pode ser um hexadecimal ou o nome que está na tabela de cores. Não modela nada: só veste um modelo que já existe.
"""
import argparse
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tomllib
import unicodedata

PREDEFINICAO = {"unity-urp": "Unity URP Lit (Metallic Smoothness)", "unity-hdrp": "Unity HDRP (Mask Map)", "unity-standard": "Unity Standard (Metallic Smoothness)",
                "unreal": "Unreal Engine (Packed)", "godot": "Godot 4 (ORM)", "separate": "Separate maps"}
# (quanto a borda gasta, quanto de mancha, sujeira de baixo, ferrugem escorrida)
ESTADO = {"new": (0, 0, False, False), "used": (0.55, 0.5, True, False), "wrecked": (0.85, 0.9, True, True)}
HEX = r"#[0-9a-fA-F]{6}\b"


def simples(t):
    t = unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode().lower()
    return " ".join(re.findall(r"[a-z0-9]+", t))


def configuracao(raiz):
    tudo = {}
    for n in ("config.toml", "config.user.toml"):
        f = raiz / ".skills-jogo" / n
        if f.is_file():
            try:
                tudo |= tomllib.loads(f.read_text(encoding="utf-8-sig")).get("art", {})
            except tomllib.TOMLDecodeError:
                sys.exit(f"Erro: {f} tem um erro de escrita. Rode config.py check.")
    return tudo


def cores(raiz, origem=None):
    """[(nome, hex)], do palette.json da color-game ou das tabelas de um arquivo de texto."""
    escolhas = [origem] if origem else [configuracao(raiz).get("palette") or "docs/design/art/palette.json", "docs/design/art.md", "docs/design/game.md"]
    for e in escolhas:
        f = raiz / e
        if not f.is_file():
            continue
        t = f.read_text(encoding="utf-8-sig")
        if f.suffix == ".json":
            try:
                achadas = [(n, r["hex"]) for n, r in json.loads(t).get("roles", {}).items()]
            except (json.JSONDecodeError, AttributeError, KeyError, TypeError):
                sys.exit(f"Erro: {f} não tem o formato que a color-game escreve.")
        else:
            achadas = []
            for linha in t.splitlines():
                hexas = re.findall(HEX, linha)
                if not hexas:
                    continue
                nome = linha.strip().strip("|").split("|")[0] if linha.lstrip().startswith("|") else linha.split(hexas[0])[0]
                nome = re.sub(r"[*_`#]|\(.*?\)", "", nome).strip(" -:.,") or "cor"
                achadas += [(nome[:40] + (f" {i + 1}" if i else ""), h) for i, h in enumerate(hexas)]
        if achadas:
            return f, achadas
    sys.exit("Erro: não achei cores em " + ", ".join(map(str, escolhas)) + ". Use a color-game, ou diga o arquivo com --from.")


def cor(valor, raiz):
    if re.fullmatch(HEX, valor):
        return valor
    f, todas = cores(raiz)
    alvo = simples(valor)
    for teste in (lambda n: n == alvo, lambda n: n.startswith(alvo), lambda n: alvo in n):
        if achadas := [h for n, h in todas if teste(simples(n))]:
            return achadas[0]
    sys.exit(f"Erro: '{valor}' não está em {f}. Há: {', '.join(n for n, _ in todas[:14])}")


def paleta(a, raiz):
    f, todas = cores(raiz, a.origem)
    saida = raiz / (a.out or pathlib.Path(configuracao(raiz).get("sources") or "art") / "palette.gpl")
    saida.parent.mkdir(parents=True, exist_ok=True)
    linhas = ["GIMP Palette", f"Name: {raiz.name}", "Columns: 4", "#"]
    linhas += [f"{int(h[1:3], 16):>3} {int(h[3:5], 16):>3} {int(h[5:7], 16):>3}\t{n}" for n, h in todas]
    saida.write_text("\n".join(linhas) + "\n", encoding="utf-8")
    print(f"{len(todas)} cores de {f.relative_to(raiz) if f.is_relative_to(raiz) else f} em {saida}")
    print("Krita: Configurações > Gerenciar recursos > Importar. GIMP e Inkscape: copie para a pasta 'palettes' do programa.")


def motor(raiz):
    if any(raiz.glob("*.uproject")):
        return "unreal"
    m = raiz / "Packages" / "manifest.json"
    if m.is_file():
        t = m.read_text(encoding="utf-8-sig")
        return "unity-hdrp" if "render-pipelines.high-definition" in t else "unity-urp" if "render-pipelines.universal" in t else "unity-standard"
    sys.exit("Erro: não achei o projeto da engine. Diga com --engine: " + ", ".join(PREDEFINICAO))


def receita(entrada, saida, a, base, ferrugem, poeira):
    gasto, mancha, chao, escorre = ESTADO[a.state]
    passos = [{"id": "bake.run", "params": {"resolution": min(a.size, 1024), "ts": "all"}}]

    def camada(nome, cor, aspereza, *mascara):
        passos.append({"id": "layer.add.fill", "params": {"name": nome, "color": cor, "roughness": aspereza, "metallic": 0}})
        passos.extend(mascara)
        if mascara and a.hard:  # quadrinho: mancha de borda dura, e não degradê
            passos.append({"id": "effect.add.levels", "params": {"target": "mask", "inLow": 0.42, "inHigh": 0.5}})
        # Cada material do modelo é um conjunto, e a camada nasce só no conjunto ativo
        passos.append({"id": "layer.instantiateAll", "params": {"copy": True}})

    camada("paint", base, a.roughness)
    if gasto:
        camada("rust", ferrugem, 0.9, {"id": "mask.add.black", "params": {}},
               {"id": "effect.add.generator", "params": {"generator": "edgeWear", "wearLevel": gasto, "wearContrast": 0.9, "grungeAmount": mancha}})
    if escorre:
        camada("rust leaks", ferrugem, 0.9, {"id": "mask.smart.apply", "params": {"name": "rust_leaks"}})
    if chao:
        camada("dust", poeira, 1, {"id": "mask.smart.apply", "params": {"name": "ground_dirt"}})
    return {"open": str(entrada), "steps": passos, "save": str(saida)}


def rodar(cmd):
    r = subprocess.run([str(c) for c in cmd], capture_output=True, text=True, encoding="utf-8", errors="replace")
    return r.returncode, (r.stdout + r.stderr).strip()


def pintar(a, raiz):
    prog = a.program or os.environ.get("TEXTURECRAFT_CLI") or shutil.which("texturecraft-cli")
    if not prog or not (shutil.which(prog) or pathlib.Path(prog).is_file()):
        sys.exit("Erro: não achei o texturecraft-cli. Instale pela página https://getartcraft.com/apps e diga onde ele está com --program ou na variável TEXTURECRAFT_CLI.")
    base, ferrugem, poeira = cor(a.base, raiz), cor(a.rust, raiz), cor(a.dust, raiz)
    alvo = a.engine or motor(raiz)
    fontes = raiz / (configuracao(raiz).get("sources") or "art") / "textures"
    pasta = (raiz / a.out) if a.out else fontes / "export"
    fontes.mkdir(parents=True, exist_ok=True)
    falhas = 0
    for m in a.models:
        modelo = m if m.startswith("builtin:") else str(pathlib.Path(m).resolve())
        if not m.startswith("builtin:") and not pathlib.Path(modelo).is_file():
            print(f"Erro: {m} não existe")
            falhas += 1
            continue
        nome = re.sub(r"[^\w-]+", "_", pathlib.Path(m.removeprefix("builtin:")).stem) + f"_{a.state}"
        projeto, roteiro, destino = fontes / f"{nome}.tcraft", fontes / f"{nome}.json", pasta / nome
        if projeto.exists() and not a.replace:
            print(f"Erro: {projeto} já existe, e pode ter pintura feita à mão. Use --replace para refazer, ou abra no programa")
            falhas += 1
            continue
        roteiro.write_text(json.dumps(receita(modelo, projeto, a, base, ferrugem, poeira), ensure_ascii=False, indent=1), encoding="utf-8")
        projeto.unlink(missing_ok=True)
        cod, dito = rodar([prog, "--no-prefs", "batch", roteiro])
        if not cod and '"failed": null' not in dito:
            cod = 1
        if not cod:
            destino.mkdir(parents=True, exist_ok=True)
            for velho in destino.glob('*.png'):  # mapas de outra engine confundiriam a importação
                velho.unlink()
            cod, dito = rodar([prog, "--no-prefs", "export", projeto, destino, "--preset", PREDEFINICAO[alvo], "--format", "png", "--size", a.size])
        if cod:
            print(f"Erro em {m}: {dito[-500:]}")
            falhas += 1
            continue
        foto = fontes / f"{nome}.png"
        cod, _ = rodar([prog, "--no-prefs", "render", projeto, foto, "--size", "900x700", "--view", "3d", "--yaw", "35", "--pitch", "30"])
        print(f"{nome}: {len(list(destino.glob('*.png')))} mapas para {alvo} em {destino}" + ("" if cod else f". Olhe a imagem: {foto}"))
    if falhas < len(a.models):
        print("Quem aprova olha no jogo, com a câmera do jogo. O arquivo .tcraft abre no programa para pintar por cima.")
    sys.exit(1 if falhas else 0)


def main():
    for x in (sys.stdout, sys.stderr):
        x.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="cmd", required=True)
    q = s.add_parser("palette", help="cores do jogo para Krita, GIMP e Inkscape")
    q.add_argument("--from", dest="origem", help="arquivo com as cores: palette.json ou .md com tabela")
    q.add_argument("--out", help="padrão: art/palette.gpl")
    r = s.add_parser("paint", help="veste modelos prontos com tinta, ferrugem e poeira")
    r.add_argument("models", nargs="+", metavar="MODELO", help=".glb, .fbx, .obj ou builtin:crate para experimentar")
    r.add_argument("--base", required=True, metavar="COR")
    r.add_argument("--rust", default="#8a4b2a", metavar="COR")
    r.add_argument("--dust", default="#c9a97a", metavar="COR")
    r.add_argument("--state", choices=ESTADO, default="used")
    r.add_argument("--hard", action="store_true", help="manchas de borda dura, para estilo de quadrinho")
    r.add_argument("--roughness", type=float, default=0.55)
    r.add_argument("--size", type=int, default=1024, choices=[256, 512, 1024, 2048, 4096])
    r.add_argument("--engine", choices=PREDEFINICAO, help="padrão: a do projeto")
    r.add_argument("--out", help="pasta dos mapas. Padrão: art/textures/export")
    r.add_argument("--program", help="caminho do texturecraft-cli")
    r.add_argument("--replace", action="store_true", help="refaz o que já existe")
    for x in (q, r):
        x.add_argument("--root", default=".")
    a = p.parse_args()
    raiz = pathlib.Path(a.root).resolve()
    if not raiz.is_dir():
        sys.exit(f"Erro: {raiz} não existe.")
    (paleta if a.cmd == "palette" else pintar)(a, raiz)


if __name__ == "__main__":
    main()
