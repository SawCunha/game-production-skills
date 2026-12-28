#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Instala o conjunto de skills de jogo em um projeto Unity ou Unreal.

  sh instalar.sh PASTA_DO_JOGO                        projeto que já existe
  sh instalar.sh PASTA_DO_JOGO --engine unity         pasta nova
  sh instalar.sh PASTA_DO_JOGO --simular              só mostra o que faria

O que ele faz, tudo dentro do projeto:
  .claude/skills/                  todas as skills deste conjunto
  .claude/settings.json            aumenta o espaço da lista de skills, para nenhuma descrição ser cortada
  .skills-jogo/biblioteca/         as skills de terceiros, achadas pela maestro
  CLAUDE.md                        um bloco que aponta para a maestro
  .gitignore                       deixa a biblioteca fora do controle de versão

Não mexe em Assets/, Content/, Source/ nem ProjectSettings/. Pode rodar de novo: atualiza sem duplicar.
"""
import argparse
import datetime
import filecmp
import json
import os
import pathlib
import shutil
import subprocess
import sys

AQUI = pathlib.Path(__file__).resolve().parent
ORIGEM = AQUI / "skills"
INICIO, FIM = "<!-- skills-jogo:inicio -->", "<!-- skills-jogo:fim -->"
BLOCO = f"""{INICIO}
## Skills de jogo
Para qualquer tarefa deste jogo, siga a skill `jogo-maestro`. O estado do projeto está em `docs/`.
As skills de outros autores ficam em `.skills-jogo/biblioteca/`. Ache a certa com
`uv run .claude/skills/jogo-maestro/scripts/rota.py buscar "assunto" --engine ENGINE`, sem abrir uma por uma.
{FIM}
"""
# Fração do contexto para a lista de skills. O padrão do Claude Code é 0.01 e corta descrições com dezenas de skills.
LISTA = 0.05
IGNORAR = [".skills-jogo/biblioteca/", ".skills-jogo/anterior/"]


def detectar(raiz):
    if (raiz / "ProjectSettings" / "ProjectVersion.txt").exists():
        return "unity"
    if any(raiz.glob("*.uproject")):
        return "unreal"
    return None


def iguais(a, b):
    c = filecmp.dircmp(a, b, ignore=["__pycache__"])
    if c.left_only or c.right_only or c.funny_files:
        return False
    _, dif, err = filecmp.cmpfiles(a, b, c.common_files, shallow=False)
    return not dif and not err and all(iguais(a / d, b / d) for d in c.common_dirs)


class Instalador:
    def __init__(self, raiz, simular):
        self.raiz, self.simular = raiz, simular
        self.anterior = raiz / ".skills-jogo" / "anterior" / datetime.datetime.now().strftime("%Y%m%d-%H%M%S")

    def diz(self, acao, alvo):
        print(f"  {'faria: ' if self.simular else ''}{acao:<10} {alvo}")

    def rel(self, p):
        return p.relative_to(self.raiz).as_posix()

    def guardar(self, pasta):
        """Move para 'anterior' em vez de apagar: a pessoa pode ter ajustado a skill."""
        self.diz("guardada", f"{self.rel(pasta)} (em {self.rel(self.anterior)})")
        if not self.simular:
            destino = self.anterior / self.rel(pasta)
            destino.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(pasta), str(destino))

    def copiar(self, origem, destino):
        if destino.exists():
            if iguais(origem, destino):
                return "igual"
            self.guardar(destino)
            estado = "atualizada"
        else:
            estado = "nova"
        if not self.simular:
            shutil.copytree(origem, destino, ignore=shutil.ignore_patterns("__pycache__"))
        return estado

    def conjunto(self, nomes, destino):
        r = [self.copiar(ORIGEM / n, destino / n) for n in nomes]
        self.diz("skills", f"{self.rel(destino)}: " + ", ".join(f"{r.count(e)} {e}(s)" for e in ("nova", "atualizada", "igual") if e in r))

    def texto(self, caminho, novo):
        velho = caminho.read_text(encoding="utf-8") if caminho.exists() else ""
        if novo == velho:
            self.diz("igual", self.rel(caminho))
            return
        self.diz("alterado" if velho else "criado", self.rel(caminho))
        if not self.simular:
            caminho.write_text(novo, encoding="utf-8")

    def claude_md(self, engine):
        p = self.raiz / "CLAUDE.md"
        t = p.read_text(encoding="utf-8") if p.exists() else ""
        bloco = BLOCO.replace("ENGINE", engine)
        if INICIO in t and FIM in t:
            t = t[: t.index(INICIO)] + bloco.rstrip("\n") + t[t.index(FIM) + len(FIM):]
        else:
            t = (t.rstrip("\n") + "\n\n" if t.strip() else "") + bloco
        self.texto(p, t)

    def ajustes(self):
        p = self.raiz / ".claude" / "settings.json"
        try:
            d = json.loads(p.read_text(encoding="utf-8-sig")) if p.exists() else {}
            atual = d.get("skillListingBudgetFraction", 0)
            if not isinstance(atual, (int, float)):
                raise ValueError
        except (ValueError, AttributeError):
            print(f'  Aviso: não entendi {self.rel(p)} e não mexi nele. Acrescente à mão: "skillListingBudgetFraction": {LISTA}')
            return
        if atual >= LISTA:
            self.diz("igual", self.rel(p))
            return
        d["skillListingBudgetFraction"] = LISTA
        self.texto(p, json.dumps(d, ensure_ascii=False, indent=2) + "\n")

    def gitignore(self):
        p = self.raiz / ".gitignore"
        t = p.read_text(encoding="utf-8") if p.exists() else ""
        faltam = [x for x in IGNORAR if x not in t.splitlines()]
        if faltam:
            t = (t.rstrip("\n") + "\n\n" if t.strip() else "") + "# Skills de jogo: refaça com o instalador\n" + "\n".join(faltam) + "\n"
        self.texto(p, t)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("pasta", help="pasta do jogo")
    p.add_argument("--engine", choices=["unity", "unreal"], help="só é preciso em pasta nova")
    m = p.add_mutually_exclusive_group()
    m.add_argument("--economico", action="store_true", help="deixa só a jogo-maestro em .claude/skills; as outras ficam na biblioteca")
    m.add_argument("--completo", action="store_true", help="padrão: todas as skills deste conjunto em .claude/skills")
    p.add_argument("--sem-parceiras", action="store_true", help="não baixa as skills de outros autores")
    p.add_argument("--simular", action="store_true", help="mostra o que faria, sem mudar nada")
    a = p.parse_args()
    sys.stdout.reconfigure(line_buffering=True)

    raiz = pathlib.Path(a.pasta).expanduser().resolve()
    if not ORIGEM.is_dir():
        sys.exit("Erro: a pasta 'skills' precisa estar ao lado do instalador. Extraia o zip inteiro.")
    if raiz == AQUI or AQUI.is_relative_to(raiz / ".claude"):
        sys.exit("Erro: indique a pasta do jogo, não a do instalador.")
    if raiz == pathlib.Path.home():
        sys.exit("Erro: indique a pasta do jogo, não a sua pasta pessoal.")
    achada = detectar(raiz) if raiz.is_dir() else None
    engine = a.engine or achada
    if not engine:
        sys.exit(f"Erro: não achei projeto Unity nem Unreal em {raiz}.\nSe a pasta é de um jogo novo, acrescente --engine unity ou --engine unreal.")
    if achada and a.engine and achada != a.engine:
        sys.exit(f"Erro: a pasta é de um projeto {achada}, mas você pediu {a.engine}.")
    if not shutil.which("git") and not a.sem_parceiras:
        sys.exit("Erro: o git não está instalado. Instale-o (https://git-scm.com/downloads) ou use --sem-parceiras.")
    if not raiz.exists() and not a.simular:
        raiz.mkdir(parents=True)

    print(f"Projeto {engine} em {raiz}" + ("  (simulação)" if a.simular else ""))
    i = Instalador(raiz, a.simular)
    nomes = sorted(d.name for d in ORIGEM.iterdir() if (d / "SKILL.md").exists())
    carregadas = ["jogo-maestro"] if a.economico else nomes
    claude, bib = raiz / ".claude" / "skills", raiz / ".skills-jogo" / "biblioteca"

    print("\n1. Conjunto")
    for n in nomes:
        if n in carregadas or not (claude / n).exists():
            continue
        if iguais(ORIGEM / n, claude / n):
            i.diz("recolhida", f"{i.rel(claude / n)} (cópia idêntica à da biblioteca)")
            if not a.simular:
                shutil.rmtree(claude / n)
        else:
            i.guardar(claude / n)
    i.conjunto(carregadas, claude)
    i.conjunto(nomes, bib / "conjunto")

    print("\n2. Skills de outros autores")
    falhou = False
    if a.sem_parceiras:
        print("  puladas (--sem-parceiras)")
    else:
        cmd = [sys.executable, str(ORIGEM / "jogo-maestro" / "scripts" / "rota.py"), "instalar", engine] + (["--simular"] if a.simular else [])
        falhou = subprocess.run(cmd, env={**os.environ, "SKILLS_JOGO_BIBLIOTECA": str(bib), "PYTHONUTF8": "1"}).returncode != 0

    print("\n3. Projeto")
    i.claude_md(engine)
    if not a.economico:
        i.ajustes()
    i.gitignore()

    if a.simular:
        print("\nNada foi mudado. Rode sem --simular para instalar.")
        return
    print("\n4. Conferência", flush=True)
    subprocess.run([sys.executable, str(claude / "jogo-maestro" / "scripts" / "rota.py"), "listar", "--raiz", str(raiz)])
    if achada:
        subprocess.run([sys.executable, str(bib / "conjunto" / "jogo-ferramentas" / "scripts" / "ferramentas.py"), "--raiz", str(raiz)])
    pedido = "Esse projeto já está começado. Adota ele para as skills." if achada and not (raiz / "docs" / "ESTADO.md").exists() else "Retoma o jogo. Qual é o próximo passo?"
    if not achada:
        pedido = "Quero começar um jogo novo. Por onde começo?"
    if not a.economico:
        print("\nNo Claude Code, /skills mostra a lista. Se ele já estava aberto, rode /reload-skills ou abra de novo.")
    print(f'\nPronto. Abra o Claude Code em {raiz} e diga: "{pedido}"')
    if falhou:
        sys.exit("Aviso: alguma skill de outro autor não foi baixada (veja o passo 2). Rode o instalador de novo para tentar outra vez.")


if __name__ == "__main__":
    main()
