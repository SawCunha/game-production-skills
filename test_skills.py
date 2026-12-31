#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Confere as skills contra o padrão de autoria da Anthropic. Sem internet:  uv run test_skills.py

https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices
"""
import csv
import json
import os
import pathlib
import re
import subprocess
import sys
import tempfile
import unittest

AQUI = pathlib.Path(__file__).resolve().parent
S = AQUI / "skills"
SKILLS = sorted(d.name for d in S.iterdir() if d.is_dir())
MDS = sorted(f for f in S.rglob("*.md") if "evals" not in f.parts) + sorted((AQUI / "agents").glob("*.md"))
# Palavras comuns em português que não existem em inglês nem são nomes fixos do conjunto
PT = re.compile(r"\b(não|são|você|também|então|quando|porque|para|com|uma|que|mais|como|isso|esta|pela|pelo|dos|das|jogador|tarefa|feito)\b", re.I)


def sem_codigo(t):
    t = re.sub(r"^\s*(`{3,}).*?^\s*\1", "", t, flags=re.M | re.S)
    return re.sub(r"`[^`\n]*`|https?://\S+|\S+\.com\S*|\b\w+(?:-\w+)+\b", "", t)


class Padrao(unittest.TestCase):
    def test_cabecalho(self):
        for n in SKILLS:
            with self.subTest(n):
                t = (S / n / "SKILL.md").read_text(encoding="utf-8")
                m = re.match(r"---\nname: ([^\n]+)\ndescription: ([^\n]+)\n---\n(.*)", t, re.S)
                self.assertTrue(m, "o cabeçalho tem só name e description, uma linha cada")
                nome, desc, corpo = m.groups()
                self.assertEqual(nome, n)
                self.assertRegex(nome, r"^[a-z0-9]+(-[a-z0-9]+)*$")
                self.assertLessEqual(len(nome), 64)
                self.assertFalse({"anthropic", "claude"} & set(nome.split("-")))
                self.assertLessEqual(len(desc), 1024)
                self.assertNotRegex(desc, r"[<>]")
                self.assertRegex(desc, r"^[A-Z][a-z]+s,? ", "terceira pessoa: 'Creates...', 'Plans...'")
                self.assertNotRegex(desc, r"\b(I|you|your)\b")
                self.assertRegex(desc, r"\bUse (when|for)\b", "diga quando usar")
                self.assertLess(corpo.count("\n"), 500)
                self.assertRegex(corpo, r"\*\*Single goal:\*\*")

    def test_em_ingles(self):
        for f in MDS:
            with self.subTest(f.relative_to(AQUI).as_posix()):
                self.assertEqual(sorted(set(PT.findall(sem_codigo(f.read_text(encoding="utf-8"))))), [])

    def test_nomes_antigos(self):
        antigos = json.loads((S / "game-maestro/references/old-names.json").read_text(encoding="utf-8"))
        self.assertLessEqual(set(antigos.values()), set(SKILLS))
        for f in [*MDS, *AQUI.glob("*.py"), AQUI / "README.md", *S.rglob("*.py"), *S.rglob("*.csv")]:
            with self.subTest(f.relative_to(AQUI).as_posix()):
                achados = re.findall(r"(?<![\w-])(" + "|".join(antigos) + r")(?![\w-])", f.read_text(encoding="utf-8"))
                self.assertLessEqual(set(achados), {"jogo-maestro", "jogo-tarefa", "gd-economia"} if f.name in ("install.py", "test_installer.py", "test_skills.py", "routing.md", "README.md") else set())

    def test_configuracao_documentada(self):
        """Cada chave está no guia com o padrão certo, e os arquivos gerados são válidos."""
        sys.path.insert(0, str(S / "game-maestro/scripts"))
        sys.dont_write_bytecode = True
        import config
        guia = (S / "game-maestro/references/configuration.md").read_text(encoding="utf-8")
        linhas = dict(re.findall(r"^\| `([\w.-]+)` \| `?([^|`]+?)`? \|", guia, re.M))
        self.assertEqual(linhas, {k: "empty" if p == "" else str(p).lower() if p is True else str(p) for k, (p, _) in config.CHAVES.items()})
        chaves = [k for t in config.textos().values() for k, _ in config.achatar(config.tomllib.loads(t))]
        self.assertEqual(sorted(chaves), sorted(config.CHAVES))
        for f in MDS:
            for k in re.findall(r"`((?:core|code|team|response|skills)\.\w+)`", f.read_text(encoding="utf-8")):
                with self.subTest(f"{f.name} -> {k}"):
                    self.assertIn(k, config.CHAVES)

    def test_acentos_no_windows(self):
        """Com a saída em cp1252, como no Windows, todo script ainda escreve em UTF-8."""
        for f in [AQUI / "install.py", *S.glob("*/scripts/*.py")]:
            if f.name in ("texts.py", "sheet.py"):  # um não roda sozinho; o outro precisa do Pillow
                continue
            with self.subTest(f.name):
                r = subprocess.run([sys.executable, str(f), "--help"], capture_output=True, env={**os.environ, "PYTHONUTF8": "0", "PYTHONIOENCODING": "cp1252"})
                self.assertEqual(r.returncode, 0, r.stderr)
                r.stdout.decode("utf-8")

    def test_nomes_em_ingles(self):
        """Nada nas skills cita pasta, estado, comando ou arquivo com o nome antigo."""
        velhos = re.compile(r"producao|tecnico/|niveis/|docs/ESTADO|`(?:fila|pronta|fazendo|revisar|feita|feito|estado|trilha|fase|rapida|completa|gravidade|entrega|tarefa|aceite)`"
                            r"|^- (?:estado|arquivos|depende de|aceite):|--(?:raiz|trilha|fase|gravidade|entrega|saida|custo|peso)\b|\.py (?:buscar|conferir|novo|nova|situacao|iniciar|analisar|aplicar|mostrar|criar)\b", re.M)
        for f in [*MDS, AQUI / "README.md", *(AQUI / "docs").glob("*.md")]:
            with self.subTest(f.relative_to(AQUI).as_posix()):
                t = f.read_text(encoding="utf-8").replace("docs/ESTADO.md", "") if f.name in ("SKILL.md", "README.md") else f.read_text(encoding="utf-8")
                self.assertEqual(velhos.findall(t), [])
        for d in ("references", "scripts", "assets"):
            for f in S.glob(f"*/{d}/*"):
                self.assertNotRegex(f.name, r"pesquisa|estado|equipe|modelos|plano|projeto|exemplo|regras|fontes")

    def test_links_do_readme_e_dos_guias(self):
        """Todo link entre o README e os guias abre um arquivo e uma seção que existem, e todo guia está no README."""
        guias = [AQUI / "README.md", *sorted((AQUI / "docs").glob("*.md"))]
        for f in guias:
            for alvo, secao in re.findall(r"\]\((?!https?:)([^)#]*)#?([^)]*)\)", re.sub(r"```.*?```", "", f.read_text(encoding="utf-8"), flags=re.S)):
                with self.subTest(f"{f.name}: {alvo}#{secao}"):
                    d = (f.parent / alvo).resolve() if alvo else f
                    self.assertTrue(d.is_file())
                    titulos = re.findall(r"^#+ (.+)$", d.read_text(encoding="utf-8"), re.M)
                    if secao:
                        self.assertIn(secao, [re.sub(r"[^\w\- ]", "", x.lower()).replace(" ", "-") for x in titulos])
        for f in guias[1:]:
            self.assertIn(f"(docs/{f.name}", guias[0].read_text(encoding="utf-8"))

    def test_referencias(self):
        """Todo arquivo citado existe, toda referência é citada pelo SKILL.md, e a longa tem índice."""
        for n in SKILLS:
            d = S / n
            corpo = (d / "SKILL.md").read_text(encoding="utf-8")
            for f in d.glob("references/*.md"):
                with self.subTest(f"{n}/{f.name}"):
                    self.assertIn(f"references/{f.name}", corpo)
                    t = f.read_text(encoding="utf-8")
                    if t.count("\n") > 100:
                        self.assertIn("## Contents", t)
            for f in d.rglob("*.md"):
                if "evals" in f.parts:
                    continue
                for c in re.findall(r"(?:\.\./[\w-]+/)?(?:references|scripts|assets)/[\w.-]+\.\w+", f.read_text(encoding="utf-8")):
                    with self.subTest(f"{f.relative_to(S)} -> {c}"):
                        self.assertTrue((d / c).exists())

    def test_toda_skill_e_alcancavel(self):
        """Skill obrigatória que ninguém acha não é usada: a maestro cita todas, e a busca as encontra por pedidos comuns."""
        maestro = (S / "game-maestro/SKILL.md").read_text(encoding="utf-8")
        self.assertEqual([n for n in SKILLS if n != "game-maestro" and f"`{n}`" not in maestro], [])
        pedidos = {"maquete da fase": ("unity-editor-blockout", "unreal-editor-blockout"), "desenho de fase 3d": ("gd-level-design",) * 2, "publicar versao": ("game-release",) * 2,
                   "mudar decisao": ("game-change",) * 2, "plano de testes": ("game-test-rounds",) * 2, "teste automatizado": ("code-tests-unity", "code-tests-unreal"),
                   "iluminacao cena": ("unity-editor-lighting", "unreal-editor-lighting"), "economia moedas": ("gd-economy",) * 2, "raytracing": ("graphics-raytracing",) * 2, "dlss": ("graphics-upscaling",) * 2}
        for q, certas in pedidos.items():
            for engine, certa in zip(("unity", "unreal"), certas):
                with self.subTest(f"{q} {engine}"):
                    r = subprocess.run([sys.executable, str(S / "game-maestro/scripts/route.py"), "search", q, "--engine", engine], capture_output=True, text=True, encoding="utf-8")
                    self.assertIn(certa, re.findall(r"^(?:call|read)  (\S+)", r.stdout, re.M))

    def test_parceiras_na_documentacao(self):
        """Toda skill de outro autor tem crédito: o pacote aparece em docs/partners.md, e os números batem."""
        d = json.loads((S / "game-maestro/references/repositories.json").read_text(encoding="utf-8"))
        t = (AQUI / "docs/partners.md").read_text(encoding="utf-8")
        for nome in d:
            self.assertIn(f"| `{nome}` |", t)
        sys.path.insert(0, str(AQUI))
        import install
        conta = lambda g: [len(install.para_engine(v["skills"], g)) for v in d.values() if v["grupos"][0] in ("comum", g)]
        u, r = conta("unity"), conta("unreal")
        self.assertIn(f"Na Unity são {len(u)} pacotes com {sum(u)} skills; na Unreal, {len(r)} com {sum(r)}.", t)
        fora = sum(v["autor"] != "SawCunha" for v in d.values())
        self.assertIn(f"Mais {fora} pacotes de outros autores", (AQUI / "README.md").read_text(encoding="utf-8"))

    def test_site(self):
        """O site está em dia com o repositório, não busca nada fora e não tem link local quebrado."""
        r = subprocess.run([sys.executable, str(AQUI / "tools/site.py"), "--check"], capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        d = AQUI / "docs"
        self.assertTrue((d / ".nojekyll").exists())
        for pagina in ("index.html", "exemplo/a-sopa-do-rei.html"):
            t = (d / pagina).read_text(encoding="utf-8")
            ids = set(re.findall(r'\bid="([^"]+)"', t))
            for alvo in re.findall(r"""(?:href|src)="([^"]+)"|url\(([^)'"]+)\)""", t):
                alvo = alvo[0] or alvo[1]
                with self.subTest(f"{pagina} {alvo[:60]}"):
                    if alvo.startswith("#"):
                        self.assertIn(alvo[1:], ids)
                    elif not alvo.startswith(("https://", "data:")):
                        self.assertTrue(((d / pagina).parent / alvo.split("#")[0]).exists())
            usadas = {c for s in re.findall(r"<svg.*?</svg>", t, re.S) for x in re.findall(r"""class=\\?"([^"\\]+)""", s) for c in x.split()}
            self.assertEqual([c for c in sorted(usadas) if not re.search(rf"\.{c}[\s,{{.:]", t)], [], "desenho sem estilo sai preto")
            self.assertNotRegex(t, r"""<(?:script|img|iframe)[^>]*src="https?:|<link rel="stylesheet"|@import""")

    def test_o_que_uma_escreve_outra_le(self):
        """Arquivo que ninguém lê é trabalho perdido: cada um da história e do nome tem quem escreve e quem usa."""
        for arquivo, escreve, leem in (("story/story.md", "gd-story", ("gd-dialogue", "game-milestones")), ("story/bible.md", "gd-story-bible", ("art-direction-2d",)),
                                       ("story/scenes/", "gd-scene-script", ("game-task", "game-milestones", "game-test-rounds")), ("story/lines.csv", "gd-dialogue", ()),
                                       ("story/storyboards/", "gd-storyboard", ("unity-editor-timeline", "unreal-editor-sequencer", "art-direction-2d")), ("design/naming.md", "gd-naming", ("store-steam", "store-epic", "store-xbox"))):
            for skill in (escreve, *leem):
                with self.subTest(f"{skill} {arquivo}"):
                    self.assertIn(arquivo, (S / skill / "SKILL.md").read_text(encoding="utf-8"))

    def test_uma_skill_leva_a_outra(self):
        """O caminho do planejamento ao teste e à publicação está nos passos, e não só nas armadilhas."""
        for de, para in (("game-maestro", "game-milestones"), ("game-milestones", "game-test-rounds"), ("game-milestones", "game-task"), ("game-task", "game-planner"), ("game-task", "game-programmer"),
                         ("game-task", "game-reviewer"), ("game-task", "game-tester"), ("game-task", "game-test-rounds"), ("game-test-rounds", "game-planner"), ("game-test-rounds", "game-tester"),
                         ("game-test-rounds", "game-fix"), ("game-fix", "game-test-rounds"), ("game-release", "game-test-rounds"), ("game-release", "game-improve"), ("game-improve", "game-task"),
                         ("game-maestro", "gd-story"), ("gd-story", "game-writer"), ("gd-story", "gd-validate-idea"), ("gd-story", "gd-validate-story"), ("gd-story", "gd-dialogue"), ("gd-story", "gd-story-bible"), ("gd-story", "gd-naming"), ("gd-concept", "gd-naming"), ("store-steam", "gd-naming"), ("game-maestro", "gd-naming"), ("gd-story", "gd-scene-script"), ("gd-story", "gd-storyboard"), ("gd-scene-script", "gd-storyboard"), ("gd-scene-script", "gd-validate-story"), ("gd-story", "game-milestones"), ("gd-validate-story", "gd-scene-script"), ("gd-dialogue", "gd-storyboard"), ("gd-idea", "gd-naming"), ("unreal-editor-sequencer", "gd-storyboard"), ("art-direction-2d", "gd-story-bible"), ("game-milestones", "gd-scene-script"),
                         ("gd-validate-story", "game-story-editor"), ("gd-dialogue", "game-writer"), ("gd-idea", "gd-validate-idea"), ("gd-validate-idea", "gd-concept"),
                         ("game-maestro", "game-marketing"), ("game-maestro", "game-closing"), ("game-release", "store-mobile"), ("game-tools", "game-teamwork"), ("game-milestones", "game-debug-tools"), ("gd-scope", "game-business"), ("gd-scope", "game-platforms"), ("game-improve", "game-live"), ("game-improve", "game-closing"), ("art-direction-3d", "art-animation-3d"), ("game-architecture", "game-mods"), ("gd-mobile", "store-mobile")):
            with self.subTest(f"{de} -> {para}"):
                corpo = (S / de / "SKILL.md").read_text(encoding="utf-8").split("\n---\n", 1)[1]
                self.assertIn(f"`{para}`", re.sub(r"^## (Pitfalls|Skills to combine)\n.*?(?=^## |\Z)", "", corpo, flags=re.M | re.S))

    def test_exemplo_de_plano_passa(self):
        t = (S / "game-maestro/references/plan-example.md").read_text(encoding="utf-8")
        with tempfile.TemporaryDirectory() as d:
            f = pathlib.Path(d) / "T012.md"
            f.write_text(re.search(r"````markdown\n(.*?)\n````", t, re.S)[1], encoding="utf-8")
            r = subprocess.run([sys.executable, str(S / "game-maestro/scripts/plan.py"), "check", str(f)], capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertRegex(r.stdout, r"(?s)Onda 1: 2.*Onda 2: 1.*P3")

    def test_sem_data_no_corpo(self):
        """O que envelhece fica em references/, com a data em que foi conferido."""
        for n in SKILLS:
            t = sem_codigo((S / n / "SKILL.md").read_text(encoding="utf-8"))
            with self.subTest(n):
                self.assertNotRegex(t, r"\b20\d\d-\d\d-\d\d\b|\b\d\d/\d\d/20\d\d\b")

    def test_nomes_citados_existem(self):
        repos = json.loads((S / "game-maestro/references/repositories.json").read_text(encoding="utf-8"))
        fora = {s for r in repos.values() for s in r["skills"]}
        prefixos = re.compile(r"`((?:gd|game|code|art|graphics|store|xr|unity-editor|unreal-editor)-[a-z0-9-]+)`")
        agentes = {f.stem for f in (AQUI / "agents").glob("*.md")}
        for f in MDS:
            for n in prefixos.findall(f.read_text(encoding="utf-8")):
                with self.subTest(f"{f.name} -> {n}"):
                    self.assertTrue(n in SKILLS or n in agentes or n in fora or n in {"unreal-editor", "unity-editor", "game-loop", "gd-economia"}, n)
        with open(S / "game-maestro/references/routes.csv", encoding="utf-8") as c:
            for r in csv.DictReader(c):
                if r["skill"].startswith(("pixelorama", "ponytail", "gd-", "code-", "art-", "xr-", "store-", "graphics-")):
                    with self.subTest(r["skill"]):
                        self.assertTrue(r["skill"] in SKILLS or r["skill"] in fora)


if __name__ == "__main__":
    unittest.main()
