#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Testa o instalador em projetos de mentira. Sem internet:  uv run test_installer.py"""
import csv
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from xml.etree import ElementTree

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI / "skills" / "game-maestro" / "scripts"))
sys.dont_write_bytecode = True
import config  # noqa: E402
import route as rota  # noqa: E402

TOTAL = sum((d / "SKILL.md").exists() and rota.serve(d.name, "unity") for d in (AQUI / "skills").iterdir())


class Teste(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(tmp.cleanup)
        self.t = pathlib.Path(tmp.name).resolve()
        self.jogo = self.t / "meu jogo ç"
        (self.jogo / "ProjectSettings").mkdir(parents=True)
        (self.jogo / "Assets").mkdir()
        (self.jogo / "ProjectSettings" / "ProjectVersion.txt").write_text("m_EditorVersion: 6000.3.1f1\n")

    def roda(self, *args, em=None, ok=True):
        r = subprocess.run([sys.executable, str(AQUI / "install.py"), *map(str, args)], cwd=em or self.jogo, stdin=subprocess.DEVNULL,
                           capture_output=True, text=True, encoding="utf-8", env={**os.environ, "PYTHONUTF8": "1"}, start_new_session=True)
        self.assertEqual(r.returncode == 0, ok, r.stdout + r.stderr)
        return r.stdout + r.stderr

    def instala(self, *args, **k):
        return self.roda("--sem-parceiras", *args, **k)

    def skills(self, onde):
        p = self.jogo / onde / "skills"
        return len(list(p.glob("*/SKILL.md"))) if p.exists() else 0

    def foto(self):
        return {p.relative_to(self.jogo).as_posix(): p.read_bytes() for p in self.jogo.rglob("*") if p.is_file()}

    def test_cada_agente_na_sua_pasta(self):
        self.instala("--para", "claude")
        self.assertEqual((self.skills(".claude"), self.skills(".agents")), (TOTAL, 0))
        self.instala("--para", "opencode")
        self.assertEqual((self.skills(".claude"), self.skills(".agents")), (0, TOTAL))
        self.assertFalse((self.jogo / "CLAUDE.md").exists())
        self.assertFalse((self.jogo / ".claude").exists())
        self.assertIn(".agents/skills/game-maestro", (self.jogo / "AGENTS.md").read_text(encoding="utf-8"))
        self.instala("--para", "claude,agy")
        self.assertEqual((self.skills(".claude"), self.skills(".agents")), (TOTAL, TOTAL))
        self.roda("--conferir")

    def test_escolhas_ficam(self):
        self.instala("--para", "todos")
        antes = self.foto()
        self.roda()
        self.assertEqual(antes, self.foto())

    def test_remover_devolve_o_projeto(self):
        (self.jogo / "CLAUDE.md").write_bytes("# Regras\r\nção\r\n".encode())
        (self.jogo / ".gitignore").write_bytes(b"Library/\r\n")
        (self.jogo / ".claude").mkdir()
        (self.jogo / ".claude" / "settings.json").write_text('{\n  "model": "opus"\n}\n', newline="\n")
        antes = self.foto()
        self.instala("--para", "todos")
        self.assertNotIn(b"\n", (self.jogo / "CLAUDE.md").read_bytes().replace(b"\r\n", b""))
        self.assertIn("CLAUDE.md", (self.jogo / "AGENTS.md").read_text(encoding="utf-8"))
        self.roda("--remover", ok=False)
        self.roda("--remover", "--sim")
        self.assertEqual(antes, self.foto())

    def test_skill_editada_e_guardada(self):
        self.instala("--para", "agy")
        s = self.jogo / ".agents" / "skills" / "gd-idea" / "SKILL.md"
        s.write_text("minha", encoding="utf-8")
        self.assertIn("gd-idea", self.roda("--conferir"))
        self.roda()
        guardadas = list((self.jogo / ".skills-jogo" / "previous").glob("*/.agents/skills/*/SKILL.md"))
        self.assertEqual([g.read_text(encoding="utf-8") for g in guardadas], ["minha"])

    def test_versao_antiga_sem_ficha(self):
        self.instala("--para", "claude")
        (self.jogo / ".skills-jogo" / "install.json").unlink()
        self.roda("--conferir", ok=False)
        self.instala("--para", "agy")
        self.assertEqual((self.skills(".claude"), self.skills(".agents")), (0, TOTAL))

    def test_nomes_antigos_saem(self):
        """Quem tinha a 1.0.0 não fica com a skill repetida, em português e em inglês. O que não é nosso fica."""
        s = self.jogo / ".claude" / "skills"
        for n in ("jogo-maestro", "jogo-tarefa", "minha"):
            (s / n).mkdir(parents=True)
            (s / n / "SKILL.md").write_text(f"---\nname: {n}\ndescription: x\n---\n", encoding="utf-8")
        self.instala("--para", "claude")
        self.assertEqual(self.skills(".claude"), TOTAL + 1)
        self.assertFalse((s / "jogo-tarefa").exists())
        self.assertTrue((s / "minha").exists())
        self.assertEqual(len(list((self.jogo / ".skills-jogo" / "previous").glob("*/.claude/skills/*/SKILL.md"))), 2)
        r = subprocess.run([sys.executable, str(s / "game-maestro/scripts/route.py"), "search", "gd-economia", "--engine", "unity"], cwd=self.jogo, capture_output=True, text=True, encoding="utf-8")
        self.assertIn("call  gd-economy", r.stdout)

    def test_lista_curta(self):
        """A lista encolhe, a busca continua lendo a descrição inteira, e 'full' desfaz."""
        def desc(n, **k):
            return rota.cabecalho(self.jogo / ".agents/skills" / n / "SKILL.md", **k)[1]
        self.instala("--para", "agy")
        inteira = rota.cabecalho(AQUI / "skills/gd-economy/SKILL.md")[1]
        self.assertLessEqual(len(desc("gd-economy", na_lista=True)), 80)
        self.assertEqual(desc("gd-economy"), inteira)
        self.assertGreater(len(desc("game-maestro", na_lista=True)), 200)
        self.assertFalse((self.jogo / ".agents/skills/unreal-editor-pcg").exists())
        c = self.jogo / config.PROJETO
        c.write_text(c.read_text(encoding="utf-8").replace('list = "short"', 'list = "full"'), encoding="utf-8")
        self.roda()
        self.assertEqual(desc("gd-economy", na_lista=True), inteira)
        self.assertFalse((self.jogo / ".skills-jogo/previous").exists())

    def test_configuracao(self):
        b = self.jogo / "_bmad"
        b.mkdir()
        (b / "config.toml").write_text('[core]\ndocument_output_language = "English"\n')
        (b / "config.user.toml").write_text('[core]\nuser_name = "Saw"\nuser_skill_level = "expert"\n')
        self.instala("--para", "todos")
        vale, erros = config.ler(self.jogo)
        self.assertEqual((erros, vale["core.user_name"], vale["core.user_skill_level"], vale["core.document_output_language"], vale["response.working_language"]), ([], "Saw", "expert", "English", "English"))
        self.assertIn("\n@.skills-jogo/config.toml\n@.skills-jogo/config.user.toml\n", (self.jogo / "CLAUDE.md").read_text(encoding="utf-8"))
        self.assertIn("`.skills-jogo/config.user.toml`.", (self.jogo / "AGENTS.md").read_text(encoding="utf-8"))
        self.assertIn(".skills-jogo/config.user.toml", (self.jogo / ".gitignore").read_text(encoding="utf-8").splitlines())
        meu = self.jogo / config.PESSOA
        meu.write_text('[response]\nlength = "detailed"\nshow_code = "tudo"\n[code]\ncomment_language = "Français"\n', encoding="utf-8")
        self.roda()
        vale, erros = config.ler(self.jogo)
        self.assertEqual((vale["response.length"], vale["response.show_code"], vale["code.comment_language"], len(erros)), ("detailed", "excerpt", "Français", 1))
        self.assertIn("show_code", self.roda("--conferir", ok=False))
        self.assertIn("que você editou", self.roda("--remover", "--sim"))
        self.assertTrue(meu.exists())
        self.assertFalse((self.jogo / config.PROJETO).exists())

    def test_pasta(self):
        self.instala("--para", "claude", em=self.jogo / "Assets")
        self.assertEqual(self.skills(".claude"), TOTAL)
        self.assertIn("Indique qual", self.instala(em=self.t, ok=False))
        novo = self.t / "novo"
        self.instala(novo, ok=False)
        self.instala(novo, "--engine", "unreal", "--para", "claude")
        self.roda(novo, "--conferir")

    def test_simular_e_listar_nao_mudam(self):
        antes = self.foto()
        self.roda("--simular")
        saida = self.roda("--parceiras")
        repos = json.loads((AQUI / "skills/game-maestro/references/repositories.json").read_text(encoding="utf-8"))
        for n, r in repos.items():
            self.assertEqual(f". {n}  (" in saida, bool({"unity", "comum"} & set(r["grupos"])), n)
        self.assertEqual(antes, self.foto())

    def test_skill_da_pessoa_com_outro_nome_fica(self):
        minha = self.jogo / ".claude" / "skills" / "minha" / "SKILL.md"
        minha.parent.mkdir(parents=True)
        minha.write_text("minha", encoding="utf-8")
        self.instala("--para", "claude")
        self.roda("--remover", "--sim")
        self.assertTrue(minha.exists())

    def test_ultima_versao_das_parceiras(self):
        """Tag nova vence; tag velha não faz voltar atrás; sem tags, o estado atual; versão que perde skill não entra."""
        import install
        repo = self.t / "autor"
        (repo / "skills/a").mkdir(parents=True)
        def g(*a):
            return subprocess.run(["git", "-c", "user.name=a", "-c", "user.email=a@a", "-c", "tag.gpgsign=false", *a], cwd=repo, capture_output=True, text=True, check=True).stdout.strip()
        def grava(texto, *marca, nome="a"):
            (repo / "skills/a/SKILL.md").write_text(f"---\nname: {nome}\ndescription: {texto}\n---\n{texto}\n")
            g("add", "."), g("commit", "-qm", texto)
            if marca:
                g("tag", *marca)
            return g("rev-parse", "HEAD")
        g("init", "-q")
        g("config", "uploadpack.allowAnySHA1InWant", "true")
        grava("um", "v1.0.0")
        conferida = grava("dois")
        r = {"url": str(repo), "commit": conferida, "skills": ["a"], "tag": "v1.0.0"}
        self.assertEqual(install.ultima(r)[0], conferida)
        self.assertEqual(install.ultima({k: v for k, v in r.items() if k != "tag"})[0], conferida)
        v2 = grava("tres", "-a", "v1.10.0", "-m", "x")
        grava("beta", "v2.0.0-beta")
        self.assertEqual(install.ultima(r), (v2, "v1.10.0"))
        def baixa(n):
            tmp = self.t / f"tmp{n}"
            tmp.mkdir()
            skills, erro, commit, recado = install.baixar_ultima("autor", r, install.ultima(r), tmp)
            self.assertIsNone(erro)
            return (skills["a"] / "SKILL.md").read_text(), commit, recado
        texto, commit, recado = baixa(1)
        self.assertIn("tres", texto)
        self.assertEqual(commit, v2)
        grava("mudou de nome", "v3.0.0", nome="b")
        texto, commit, recado = baixa(2)
        self.assertIn("dois", texto)
        self.assertEqual(commit, conferida)
        self.assertIn("não tem mais a", recado)
        self.assertIsNone(install.ultima({"url": str(self.t / "nada"), "commit": "x"}))

    def test_versao_minima(self):
        """Abaixo da mínima não entra, nem se já estava; a partir dela entra; sem internet, fica a que já atendia."""
        import contextlib, io
        import install
        r = {"url": "x", "commit": "velho", "skills": ["a"], "tag": "v0.4.0", "minimo": "v0.4.1", "licenca": "MIT"}
        self.assertEqual([install.atende(r, t) for t in ("v0.4.0", "v0.4.1", "v0.10.0", "v0.4.1-beta", None)], [False, True, True, False, False])
        self.assertTrue(install.atende({}, None))
        m = install.rota.REPOS[install.MESHMIND]
        self.assertEqual([install.atende(m, t) for t in ("v0.4.1", "v0.5.0", "v0.5.1")], [False, True, True])
        guarda = install.ultima, install.baixar, install.rota.REPOS
        self.addCleanup(lambda: (setattr(install, "ultima", guarda[0]), setattr(install, "baixar", guarda[1]), setattr(install.rota, "REPOS", guarda[2])))
        install.rota.REPOS = {"p": r}
        def roda(nova, antes=None, conferidas=False, erro=None):
            i = install.Instalador(self.jogo, False)
            i.pacotes = {"p": antes} if antes else {}
            install.ultima = lambda _: nova
            install.baixar = lambda n, q, t: ({}, erro) if erro else ((t / n).mkdir(exist_ok=True), ({"a": t / n}, None))[1]
            tmp = self.t / "min"
            tmp.mkdir(exist_ok=True)
            with contextlib.redirect_stdout(io.StringIO()) as s:
                fontes, _, falhou = i.parceiras(["p"], "unity", {}, tmp, "short", conferidas)
            return sorted(fontes), i.pacotes.get("p", {}).get("tag"), falhou, s.getvalue()
        velha = {"commit": "velho", "skills": ["a"], "tag": "v0.4.0"}
        for x in (roda(("velho", "velho"), velha), roda(("n", "v0.4.1"), velha, conferidas=True)):
            self.assertEqual(x[:3], ([], None, False))
            self.assertIn("esperando", x[3])
        self.assertEqual(roda(("n", "v0.4.1"), velha)[:3], (["a"], "v0.4.1", False))
        self.assertEqual(roda(("n", "v0.5.0"))[:3], (["a"], "v0.5.0", False))
        self.assertEqual(roda(None, velha)[:3], ([], None, True))
        x = roda(("n", "v0.4.1"), erro="caiu")  # não volta para a conferida, que é velha
        self.assertEqual((x[0], x[2]), ([], True))

    def test_montar_parceira(self):
        """Prefixo, pasta de apoio, trocas de caminho e nota entram na cópia, não no original."""
        sys.path.insert(0, str(AQUI))
        import install as instalar
        r = instalar.rota.REPOS["pixel-pixelorama"]
        d = self.t / "repo"
        (d / "rules").mkdir(parents=True)
        (d / "rules" / "01.md").write_text("regra")
        (d / "README.md").write_text("leia")
        (d / "fix").mkdir()
        original = "---\nname: fix\ndescription: Fix art\n---\n\n# Fix\n\nVeja [r](../rules/01.md).\n"
        (d / "fix" / "SKILL.md").write_text(original)
        s = instalar.montar(d, self.t / "pronto", r)
        self.assertEqual(set(s), {"pixelorama-fix", "pixelorama-regras"})
        t = (s["pixelorama-fix"] / "SKILL.md").read_text(encoding="utf-8")
        self.assertTrue(t.startswith("---\nname: pixelorama-fix\ndescription: Fix art\n---\n"))
        self.assertIn("Note from skills-jogo", t)
        self.assertTrue((s["pixelorama-fix"] / "../pixelorama-regras/rules/01.md").resolve().exists())
        self.assertIn("(../pixelorama-regras/rules/01.md)", t)
        self.assertEqual((d / "fix" / "SKILL.md").read_text(), original)

    def test_subagentes_no_formato_de_cada_um(self):
        self.instala("--para", "todos")
        le = lambda p: (self.jogo / p).read_text(encoding="utf-8")
        self.assertIn("model: haiku", le(".claude/agents/game-researcher.md"))
        self.assertIn("model: opus", le(".claude/agents/game-planner.md"))
        self.assertIn("model: sonnet\neffort: high", le(".claude/agents/game-programmer.md"))
        o = le(".opencode/agents/game-programmer.md")
        # As obrigatórias já vão dentro do subagente, conforme a engine e o que foi instalado
        self.assertIn("skills:\n  - code-quality-csharp\n---\n", le(".claude/agents/game-programmer.md"))
        self.assertIn("skills:\n  - ../skills/game-test-rounds\n---\n", le(".agents/agents/game-tester.md"))
        self.assertTrue((self.jogo / ".agents/agents/../skills/game-test-rounds/SKILL.md").is_file())
        self.assertNotIn("skills:\n", le(".claude/agents/game-researcher.md"))
        self.assertIn("mandatory", (self.jogo / "CLAUDE.md").read_text(encoding="utf-8"))
        self.assertRegex(o, r"model: \S+/\S*sonnet\S*\nvariant: high")
        self.assertNotIn("edit: deny", o)
        self.assertNotIn("edit: deny", le(".opencode/agents/game-planner.md"))
        self.assertIn("edit: deny", le(".opencode/agents/game-researcher.md"))
        self.assertIn("edit: deny", le(".opencode/agents/game-reviewer.md"))
        self.assertIn("edit: deny", le(".opencode/agents/game-tester.md"))
        self.assertIn("model: flash", le(".agents/agents/game-researcher.md"))
        self.assertIn("model: pro", le(".agents/agents/game-planner.md"))
        # quem troca o modelo não perde a troca ao atualizar
        f = self.jogo / ".opencode/agents/game-programmer.md"
        f.write_text(o.replace("variant: high", "variant: max"), encoding="utf-8")
        self.assertIn("mantido", self.roda())
        self.assertIn("variant: max", f.read_text(encoding="utf-8"))
        self.roda("--conferir")
        falso = self.t / "tc"  # com um servidor MCP ligado, a pasta do Antigravity também sai
        falso.write_text("x")
        os.environ["TEXTURECRAFT_CLI"] = str(falso)
        self.addCleanup(os.environ.pop, "TEXTURECRAFT_CLI", None)
        self.roda()
        self.assertTrue((self.jogo / ".agents/mcp_config.json").exists())
        self.roda("--para", "claude")
        self.assertTrue(f.exists())
        self.assertFalse((self.jogo / ".agents").exists())

    def script(self, nome, *a, ok=True):
        return self.solto(f"game-maestro/scripts/{nome}", *a, ok=ok)

    def solto(self, caminho, *a, ok=True):
        r = subprocess.run([sys.executable, str(AQUI / "skills" / caminho), *map(str, a)], cwd=self.jogo, capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(r.returncode == 0, ok, r.stdout + r.stderr)
        return r.stdout + r.stderr

    def achar(self, padrao):
        return sorted(p.relative_to(self.jogo / "docs").as_posix() for p in (self.jogo / "docs").glob(padrao) if p.is_file())

    def idioma(self, qual):
        p = self.jogo / config.PROJETO
        p.parent.mkdir(exist_ok=True)
        p.write_text(f'[core]\ndocument_output_language = "{qual}"\n', encoding="utf-8")

    def test_rules_e_protecao(self):
        """Cada ferramenta recebe no seu formato, só da engine, e o que é da pessoa fica."""
        s = self.jogo / ".claude/settings.json"
        s.parent.mkdir()
        s.write_text('{"permissions": {"deny": ["Edit(*.meta)", "Bash(rm *)"]}, "hooks": {"Stop": [{"hooks": [{"type": "command", "command": "meu"}]}]}}')
        antes = json.loads(s.read_text())
        r = self.instala("--para", "todos")
        self.assertIn("barra git perigoso", r)
        d = json.loads(s.read_text(encoding="utf-8"))
        self.assertEqual(d["permissions"]["deny"].count("Edit(*.meta)"), 1)
        self.assertIn("Edit(*.unity)", d["permissions"]["ask"])
        self.assertEqual([len(d["hooks"][x]) for x in ("SessionStart", "PreToolUse", "SubagentStop", "Stop")], [1, 1, 1, 2])
        claude, agy = ((self.jogo / x / "rules/game-code.md").read_text(encoding="utf-8") for x in (".claude", ".agents"))
        self.assertIn('paths:\n  - "**/Assets/**/*.cs"\n', claude)
        self.assertIn('trigger: glob\nglobs: "**/Assets/**/*.cs, **/Packages/**/*.cs"', agy)
        self.assertEqual(len(list((self.jogo / ".claude/rules").glob("*.md"))), 13)
        self.assertNotIn("Unreal", claude)
        # A pessoa tira uma proteção e muda uma rule: atualizar não desfaz
        d["permissions"]["ask"].remove("Edit(*.asset)")
        s.write_text(json.dumps(d))
        (self.jogo / ".claude/rules/game-docs.md").write_text("minha")
        self.roda()
        self.assertNotIn("Edit(*.asset)", s.read_text(encoding="utf-8"))
        self.assertEqual((self.jogo / ".claude/rules/game-docs.md").read_text(), "minha")
        foto = self.foto()
        self.roda()
        self.assertEqual(foto, self.foto())
        self.roda("--sem-hooks", "--sem-rules")
        d = json.loads(s.read_text(encoding="utf-8"))
        self.assertEqual({k: d[k] for k in antes}, antes)
        self.assertFalse((self.jogo / ".agents/hooks.json").exists())
        self.roda()  # a escolha fica
        self.assertNotIn("hooks.py", s.read_text(encoding="utf-8"))
        self.roda("--com-hooks")
        self.assertIn("hooks.py", s.read_text(encoding="utf-8"))
        self.roda("--remover", "--sim")
        self.assertEqual(json.loads(s.read_text(encoding="utf-8")), antes)

    def test_hooks(self):
        """Os scripts recebem o que cada ferramenta manda e respondem no formato dela."""
        self.instala("--para", "claude,agy")
        def hook(quando, e, agy=False, cru=False):
            pasta = ".agents" if agy else ".claude"
            r = subprocess.run([sys.executable, str(self.jogo / pasta / "skills/game-maestro/scripts/hooks.py"), quando, *(["--tool", "agy"] if agy else [])], cwd=self.jogo / "Assets",
                               input=e if cru else json.dumps(e), capture_output=True, text=True, encoding="utf-8", env={**os.environ, "PYTHONUTF8": "1"})
            self.assertEqual(r.returncode, 0, r.stderr)
            return json.loads(r.stdout) if r.stdout else None
        def git(comando, agente="", agy=False):
            e = {"toolCall": {"name": "run_command", "args": {"CommandLine": comando}}, "conversationId": agente or "a", "rootConversationId": "a"} if agy else {"tool_name": "Bash", "tool_input": {"command": comando}, "agent_type": agente}
            r = hook("guard", e, agy)
            return r and (r["decision"] if agy else r["hookSpecificOutput"]["permissionDecision"])
        self.assertIsNone(hook("start", {}))  # projeto ainda sem docs/
        for comando, agente, espera in (
                ("git stash", "game-programmer", "deny"), ("cd x && git -C . reset --hard", "game-programmer", "deny"), ('bash -c "git checkout ."', "game-tester", "deny"),
                ("git stash", "", None), ("git stash", "general-purpose", None), ("git stash list", "game-reviewer", None), ("git log; git diff", "game-reviewer", None),
                ('echo "git stash"', "game-programmer", None), ("grep -r 'git reset' .", "game-programmer", None),
                ("git push --force", "", "ask"), ("git push origin +main", "", "ask"), ("git push -fu origin x", "", "ask"), ("git push origin main", "", None), ("git push origin v1.2.0", "", "ask"),
                ("gh release create v1", "", "ask"), ("gh release view", "", None), ("steamcmd +login x +run_app_build a.vdf +quit", "", "ask"), ("butler push build saw/jogo:win", "", "ask"),
                ("git commit -m \"$(cat <<'EOF'\nit's done, no git push --force here\nEOF\n)\"", "", None)):
            with self.subTest(comando):
                self.assertEqual(git(comando, agente), espera)
        self.assertEqual(git("git stash", "b", agy=True), "deny")
        self.assertIsNone(git("git stash", agy=True))
        def arquivo(p):
            r = hook("guard", {"toolCall": {"name": "edit_file", "args": {"Path": p}}}, agy=True)
            return r and r["decision"]
        self.assertEqual([arquivo(x) for x in ("/j/Assets/a.cs.meta", "/j/Assets/F.unity", "/j/Library/x.txt", "/j/Assets/a.cs", "/j/.env")], ["deny", "ask", "deny", None, "deny"])
        # Situação, índice e conferência
        self.script("project.py", "init", "--engine", "Unity 6000.3")
        self.assertIn("Próximo passo", hook("start", {"source": "compact"})["hookSpecificOutput"]["additionalContext"])
        self.assertIn("Próximo passo", hook("start", {}, agy=True)["injectSteps"][0]["systemMessage"]["systemMessage"])
        self.assertIsNone(hook("finish", {}))
        d = self.jogo / "docs"
        (d / "design").mkdir(exist_ok=True)
        (d / "design/novo.md").write_text("# Novo assunto\n", encoding="utf-8")
        git("git add -A && git commit -m x")
        self.assertIn("novo.md", (d / "INDEX.md").read_text(encoding="utf-8"))
        boa = re.search(r"```markdown\n(# Story.*?)```", (AQUI / "skills/gd-story/SKILL.md").read_text(encoding="utf-8"), re.S)[1]
        (d / "design/story").mkdir()
        (d / "design/story/story.md").write_text(boa, encoding="utf-8")
        self.assertIsNone(hook("finish", {}))
        ruim = re.sub(r"(?m)^\| S2 .*\n", "", boa)
        (d / "design/story/story.md").write_text(ruim, encoding="utf-8")
        r = hook("finish", {})
        self.assertEqual(r["decision"], "block")
        self.assertIn("story.py", r["reason"])
        self.assertIsNone(hook("finish", {}))  # avisa uma vez, não prende
        (d / "design/story/story.md").write_text(ruim + "\n", encoding="utf-8")
        self.assertIsNone(hook("finish", {"stop_hook_active": True}))
        # Desligar no config, e entrada estranha não derruba nada
        c = self.jogo / ".skills-jogo/config.toml"
        c.write_text(c.read_text(encoding="utf-8").replace("git = true", "git = false").replace("resume = true", "resume = false"), encoding="utf-8")
        self.assertIsNone(git("git stash", "game-programmer"))
        self.assertIsNone(hook("start", {}))
        self.assertIsNone(hook("guard", "isto não é json", cru=True))

    def test_episodios(self):
        """História por episódio: as cenas mudam de lugar, tudo é conferido junto e cada um tem o seu índice."""
        self.script("project.py", "init")
        d = self.jogo / "docs/design/story"
        (d / "scenes").mkdir(parents=True)
        modelo = lambda s: re.search(r"```markdown\n(---.*?|# .*?)```", (AQUI / f"skills/{s}/SKILL.md").read_text(encoding="utf-8"), re.S)[1]
        (d / "story.md").write_text(modelo("gd-story"), encoding="utf-8")
        (d / "scenes/S3.md").write_text("# S3: O tabuleiro\nComo na S1.\n", encoding="utf-8")
        (d / "lines.csv").write_text("id,scene,speaker,text,context,max,status\nS3_KING_010,S3,King Brás,Joga.,Ao Tomé,,draft\n", encoding="utf-8")
        roda = lambda *a, ok=True: self.solto("gd-story/scripts/story.py", *a, "--root", self.jogo, ok=ok)
        roda("episode", "ab", ok=False)
        self.assertIn("4 cena(s)", roda("episode", "AB", "--title", "O castelo"))
        self.assertIn("Como na AB-S1", (d / "episodes/AB/scenes/AB-S3.md").read_text(encoding="utf-8"))
        self.assertIn("S3_KING_010,AB-S3,", (d / "episodes/AB/lines.csv").read_text(encoding="utf-8"))
        self.assertIn("AB-S1, AB-S2, AB-S3 | AB-S4", (d / "episodes/AB/episode.md").read_text(encoding="utf-8"))
        self.assertFalse((d / "scenes").exists())
        self.assertIn("4 cena(s)", roda("check"))
        self.solto("gd-dialogue/scripts/lines.py", "check", "--root", self.jogo)
        # Promessa que atravessa: vale citar episódio sem cenas, e a ordem é conferida
        f = d / "story.md"
        base = f.read_text(encoding="utf-8").replace("| AB | O castelo | | draft |", "| AB | O castelo | | draft |\n| CD | A volta | | idea |")
        promessa = "\n## Campanha\n| Promise | Kind | What | Planted | Paid |\n|---|---|---|---|---|\n| P9 | setup | x | {} | {} |\n"
        f.write_text(base + promessa.format("AB-S1", "CD"), encoding="utf-8")
        self.assertIn("2 episódio(s)", roda("check"))
        f.write_text(base + promessa.format("CD", "AB-S1"), encoding="utf-8")
        roda("check", ok=False)
        f.write_text(base + promessa.format("ZZ", "CD"), encoding="utf-8")
        self.assertIn("ZZ", roda("check", ok=False))
        f.write_text(base, encoding="utf-8")
        (d / "validation.md").write_text("# ok\n", encoding="utf-8")
        self.assertIn("episódio AB: escrever o roteiro de AB-S1, AB-S2, AB-S4", self.script("project.py", "status"))
        e = d / "episodes/AB/episode.md"
        e.write_text(e.read_text(encoding="utf-8").replace("**Step:**", "**Step:** done"), encoding="utf-8")
        self.assertIn("episódio CD: escrever episode.md", self.script("project.py", "status"))
        geral = (self.jogo / "docs/INDEX.md").read_text(encoding="utf-8")
        self.assertRegex(geral, r"(?m)^AB/ \d+ 1 scenes")
        self.assertNotIn("AB-S3.md", geral)
        self.assertIn("AB-S3.md", (d / "episodes/AB/INDEX.md").read_text(encoding="utf-8"))

    def test_quem_fez_nao_confere(self):
        """O registro recusa quem fez e conferiu, o status acusa o que falta, e o hook lembra uma vez."""
        self.instala("--para", "claude,opencode")
        self.script("project.py", "init")
        d = self.jogo / "docs/design/story"
        d.mkdir(parents=True)
        h = self.jogo / ".agents/skills/game-maestro/scripts/hooks.py"
        def hook(quando, dados):
            r = subprocess.run([sys.executable, str(h), quando, "--tool", "opencode"], input=json.dumps(dados), capture_output=True, text=True, encoding="utf-8")
            self.assertEqual((r.returncode, r.stderr), (0, ""))
            return json.loads(r.stdout) if r.stdout.strip() else None
        hook("start", {})
        falas = lambda n: "id,scene,speaker,text,context,max,status\n" + "".join(f"BARK_ANA_{i:03},BARK,Ana,Vai logo que a onda vem aí.,Para todos no fim da onda,60,draft\n" for i in range(10, 10 + n))
        (d / "lines.csv").write_text(falas(3), encoding="utf-8")
        self.assertIsNone(hook("finish", {}))  # pouco: não incomoda
        (d / "lines.csv").write_text(falas(60), encoding="utf-8")
        s = hook("finish", {})["text"]
        self.assertIn("no game-writer and no game-story-editor", s)
        self.assertIsNone(hook("finish", {}))
        hook("guard", {"agent": "game-writer"})
        hook("guard", {"agent": "game:game-story-editor"})
        (d / "lines.csv").write_text(falas(120), encoding="utf-8")
        self.assertIsNone(hook("finish", {}))
        p = self.jogo / "prototypes/a"
        p.mkdir(parents=True)
        (p / "BRIEF.md").write_text("QUESTION: x\nRESULT: 2026-01-02, keep provisório. Falta gente de fora\n", encoding="utf-8")
        (p / "index.html").write_text("x" * 5000, encoding="utf-8")
        hook("guard", {"agent": "game-programmer"})
        self.assertIn("no game-tester was called", hook("finish", {})["text"])
        s = self.script("project.py", "status")
        self.assertIn("Sem registro de quem conferiu: docs/design/story/lines.csv, prototypes/a.", s)
        self.assertIn("Protótipo prototypes/a: falta a resposta", s)
        f = "docs/design/story/lines.csv"
        a = lambda *x, ok=True: self.script("work.py", "add", "Falas", "--files", *x, ok=ok)
        a(f, "--by", "game-writer x2", "--checked", "game-writer", ok=False)
        a(f, "--by", "main", ok=False)
        a("nada.md", "--by", "main", "--checked", "user", ok=False)
        a(f, "--by", "game-writer x2", "--checked", "game-story-editor")
        self.assertIn("conferiu: prototypes/a.", self.script("project.py", "status"))
        a("prototypes/a/index.html", "--by", "main", "--why", "só para medir")
        self.assertNotIn("Sem registro", self.script("project.py", "status"))
        self.script("work.py", "check")

    def test_folha_da_tela(self):
        """A folha de teste da arte 3D mede claro e escuro, e recusa ponto fora da tela."""
        faz = lambda *a: subprocess.run(["uv", "run", "-q", str(AQUI / "skills/art-direction-3d/scripts/screens.py"), *map(str, a)], capture_output=True, text=True, encoding="utf-8")
        tela = self.jogo / "tela.ppm"
        tela.write_bytes(b"P6 900 600 255\n" + (b"\x20\x20\x20" * 450 + b"\xd8\x36\x1c" * 450) * 600)
        r = faz(tela, "--out", self.jogo / "a/folha.png", "--spot", "escuro=100,100,40", "--spot", "carro=700,100,40", "--spot", "par=100,300,40")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertTrue((self.jogo / "a/folha.png").stat().st_size > 1000)
        self.assertRegex(r.stdout, r"escuro e carro: diferença de claro e escuro de \d\d em 255\n")
        self.assertIn("escuro e par: diferença de claro e escuro de 0 em 255. Pouca", r.stdout)
        self.assertIn("Cor forte: 50%", r.stdout)
        r = faz(tela, "--out", self.jogo / "c.png", "--spot", "chao=100,100,40", "--spot", "carro=700,100,40", "--spot", "borda=450,300,80", "--against", "chao")
        self.assertNotIn("carro e borda", r.stdout)
        self.assertRegex(r.stdout, r"borda: .*coisas diferentes")
        self.assertNotEqual(faz(tela, "--out", self.jogo / "d.png", "--against", "nada").returncode, 0)
        self.assertNotEqual(faz(tela, "--out", self.jogo / "b.png", "--spot", "x=5000,1,10").returncode, 0)

    def test_modelo_3d(self):
        """O check_model.py mede o GLB com escala e posição dos objetos, e recusa o que passa do limite."""
        def glb(nome, escala, sobe, normais=True):
            at = {"POSITION": 0, "TEXCOORD_0": 0} | ({"NORMAL": 0} if normais else {})
            doc = {"asset": {"version": "2.0"}, "scene": 0, "scenes": [{"nodes": [0]}], "materials": [{}],
                   "nodes": [{"children": [1], "scale": [escala] * 3}, {"name": "body", "mesh": 0, "translation": [0, sobe, 0]}],
                   "meshes": [{"primitives": [{"attributes": at, "indices": 1, "material": 0}]}],
                   "accessors": [{"count": 24, "min": [-1, -1, -2], "max": [1, 1, 2]}, {"count": 36}]}
            j = json.dumps(doc).encode()
            j += b" " * (-len(j) % 4)
            (self.jogo / nome).write_bytes(b"glTF" + (2).to_bytes(4, "little") + (20 + len(j)).to_bytes(4, "little") + len(j).to_bytes(4, "little") + b"JSON" + j)
            return self.jogo / nome
        faz = lambda *a: subprocess.run([sys.executable, str(AQUI / "skills/art-import-3d/scripts/check_model.py"), *map(str, a)], capture_output=True, text=True, encoding="utf-8")
        r = faz(glb("certo.glb", 0.5, 1), "--height", 1, "--max-triangles", 12, "--max-materials", 1)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn("1.00 de largura, 1.00 de altura e 2.00 de fundo", r.stdout)
        self.assertIn("  Certo", r.stdout)
        r = faz(glb("grande.glb", 100, 0, False), "--height", 1.6, "--max-triangles", 10)
        self.assertEqual(r.returncode, 1)
        for t in ("altura de 200.00 m", "12 triângulos, e o limite é 10", "centímetros", "pivô não está", "sem normais: body"):
            self.assertIn(t, r.stdout)
        (self.jogo / "ruim.glb").write_bytes(b"glTF\x02")
        r = faz(self.jogo / "ruim.glb", self.jogo / "carro.fbx")
        self.assertEqual((r.returncode, r.stderr), (1, ""))
        self.assertIn("só leio .glb e .gltf", r.stdout)
        certo = (self.jogo / "certo.glb").read_bytes()
        (self.jogo / "cortado.glb").write_bytes(certo[:8] + (len(certo) + 50).to_bytes(4, "little") + certo[12:])
        malha = {"primitives": [{"attributes": {"POSITION": 0, "NORMAL": 0, "TEXCOORD_0": 0}}]}
        base = {"meshes": [malha], "accessors": [{"count": 36, "min": [-1, 0, -1], "max": [1, 2, 1]}], "scenes": [{"nodes": [0, 1, 2]}]}
        def gltf(nome, **k):
            (self.jogo / nome).write_text(json.dumps(base | k), encoding="utf-8")
            return self.jogo / nome
        r = faz(gltf("lod.gltf", nodes=[{"name": n, "mesh": 0} for n in ("Car", "Car_LOD1", "UCX_Car_01")]), "--max-triangles", 12, "--height", 2)
        self.assertEqual(r.returncode, 0, r.stdout)
        r = faz(gltf("pele.gltf", nodes=[{"name": "a", "mesh": 0, "skin": 0, "scale": [100] * 3}, {}, {}], skins=[{"joints": [1]}]), "--height", 2)
        self.assertEqual(r.returncode, 0, r.stdout)
        ruins = [self.jogo / "cortado.glb", gltf("dobro.gltf", nodes=[{"children": [1, 1]}, {}, {}]), gltf("texto.gltf", nodes=["x", "y", "z"]),
                 gltf("bin.gltf", nodes=[{"mesh": 0}, {}, {}], buffers=[{"uri": "falta.bin"}])]
        r = faz(*ruins)
        self.assertEqual((r.returncode, r.stderr, r.stdout.count("FALHA")), (1, "", 4), r.stdout)

    def test_arte_2d(self):
        """O sheet.py troca o * pelos nomes e confere a paleta; o level2d.py não dá a moeda a quem morre."""
        (self.jogo / "f").mkdir()
        cria = "from PIL import Image\nim = Image.new('RGBA', (8, 8))\nim.putpixel((3, 3), (255, 0, 0, 255))\nim.save(r'%s')\n"
        subprocess.run(["uv", "run", "-q", "--with", "pillow", "python", "-c", cria % (self.jogo / "f/a_1.png")], check=True)
        folha = lambda pal: subprocess.run(["uv", "run", "-q", str(AQUI / "skills/art-import-2d/scripts/sheet.py"), "check", str(self.jogo / "f" / "*.png"), "--palette", str(pal)], capture_output=True, text=True, encoding="utf-8")
        for cor, codigo in (("ff0000", 0), ("00ff00", 1)):
            (self.jogo / "p.hex").write_text(cor + "\n", encoding="utf-8")
            r = folha(self.jogo / "p.hex")
            self.assertEqual(r.returncode, codigo, r.stdout + r.stderr)
        self.assertIn("1 cor(es) fora da paleta: #ff0000", r.stdout)
        fase = lambda t: subprocess.run([sys.executable, str(AQUI / "skills/gd-levels-2d/scripts/level2d.py"), "check", str(t)], capture_output=True, text=True, encoding="utf-8")
        m = self.jogo / "m.txt"
        m.write_text("\n".join([" " * 24, " " * 24, "          o             ".ljust(24), " ".ljust(24), "E S" + " " * 21, "#####" + "^" * 19]) + "\n", encoding="utf-8")
        r = fase(m)
        self.assertIn("Coletável: 0 de 1", r.stdout, r.stderr)

    def test_furos_de_roteiro(self):
        """O facts.py acha a contradição, e na ordem livre avisa quando ela só existe em algum caminho."""
        d = self.jogo / "docs/design/story"
        d.mkdir(parents=True)
        cena = lambda s, quem="Ana": f"| {s} | 1 | {quem} | x | y | a{s} | b{s} | {'start' if s.endswith('1') and s in ('S1', 'E1-S1') else 'but'} | |"
        topo = "| Character | Wants | Voice |\n|---|---|---|\n| Ana | a | b |\n| Rui | a | b |\n\n"
        tab = "| Scene | Level | Who | Wants | Obstacle | Before | After | Link | Promises |\n|---|---|---|---|---|---|---|---|---|\n"
        (d / "story.md").write_text(topo + tab + "\n".join([cena("S1"), cena("S2", "Ana, Rui"), cena("S3"), cena("S4", "Rui")]) + "\n", encoding="utf-8")
        script = AQUI / "skills/gd-plot-holes/scripts/facts.py"
        def faz(linhas, acao="check"):
            (d / "facts.csv").write_text("scene,kind,who,what,value,why,note\n" + linhas, encoding="utf-8")
            r = subprocess.run([sys.executable, str(script), acao, "--root", str(self.jogo)], capture_output=True, text=True, encoding="utf-8")
            self.assertEqual(r.stderr, "")
            return r.returncode, r.stdout
        c, s = faz("0,learns,Rui,segredo,,\nS1,is,Porta,state,open,,\nS2,learns,Ana,segredo,,,Rui conta\nS3,knows,Ana,segredo,,\nS4,knows,Rui,segredo,,\nS4,needs,Porta,state,open,\nS1,time,,day,1,\nS4,time,,day,3,\n")
        self.assertEqual(c, 0, s)
        c, s = faz("S1,knows,Ana,segredo,,\nS2,learns,Ana,Segredo,,\nS2,is,Porta,state,shut,vento\nS4,needs,Porta,state,open,\nS3,is,Rui,status,dead,\nS1,time,,day,5,\nS3,time,,day,2,\nS4,knows,Rui,senha,,\nS9,is,a,b,c,\n")
        self.assertEqual(c, 1)
        for t in ("S1: Ana já sabe 'segredo', e só aprende depois, em S2", "mas está shut desde S2", "S4: Rui aparece, mas está dead desde S3", "S3: acontece em 2", "S4: Rui já sabe 'senha', e nenhuma cena", "não existe a cena S9"):
            self.assertIn(t, s)
        # a nota não cala a mudança, a ordem das linhas vale dentro da cena, e o roteiro diz quem está nela
        (d / "scenes").mkdir()
        (d / "scenes/S4.md").write_text("# S4\n\n- when: 7 noite\n- who: Rui, Ana\n\n## Knowledge\n| Fact | Learned by | Used by |\n|---|---|---|\n| F1 | Ana, Player | Rui |\n", encoding="utf-8")
        c, s = faz("0,is,Porta,state,open,,\nS1,is,Porta,state,shut,,estava assim\nS1,needs,Porta,state,open,,\nS2,needs,Porta,state,shut,,\nS2,is,Porta,state,open,vento,\nS3,is,Ana,status,dead,tiro,\nS3,is,Rui,status,partiu,,\n")
        for t in ("S1: Porta, state passa de open para shut, sem motivo", "S1: precisa de Porta, state = open, mas está shut desde S1", "S4: Ana aparece, mas está dead", "não têm as mesmas pessoas: Ana", "status 'partiu' não diz"):
            self.assertIn(t, s)
        self.assertNotIn("S2: precisa", s)
        (d / "facts.csv").unlink()
        self.solto("gd-plot-holes/scripts/facts.py", "create", "--root", self.jogo)
        self.assertIn("S4,time,,day,7,,7 noite\nS4,learns,Ana,F1,,,do roteiro\nS4,learns,Player,F1", (d / "facts.csv").read_text(encoding="utf-8"))
        eps = "| Episode | Title | After |\n|---|---|---|\n| E1 | a | |\n| E2 | b | E1 |\n| E3 | c | E1 |\n| E4 | d | E2 or E3 |\n"
        (d / "story.md").write_text(topo + eps, encoding="utf-8")
        for n in range(1, 5):
            (d / f"episodes/E{n}").mkdir(parents=True)
            (d / f"episodes/E{n}/episode.md").write_text(tab + cena(f"E{n}-S1") + "\n", encoding="utf-8")
        c, s = faz("E2-S1,learns,Ana,segredo,,\nE4-S1,knows,Ana,segredo,,\n")
        self.assertIn("há um caminho em que não passou por E2-S1", s)
        self.assertEqual(faz("E2-S1,learns,Ana,segredo,,\nE3-S1,learns,Ana,segredo,,\nE4-S1,knows,Ana,segredo,,\n")[0], 0)

    def test_arquivo_pesado(self):
        """Mais de 50 MB fora do LFS pede confirmação; no LFS, passa."""
        self.instala("--para", "opencode")
        git = lambda *a: subprocess.run(["git", "-C", str(self.jogo), *a], check=True, capture_output=True)
        git("init", "-q")
        (self.jogo / "Assets").mkdir(exist_ok=True)
        with open(self.jogo / "Assets/carro ção.fbx", "wb") as f:
            f.truncate(51 * 1024 * 1024)
        h = self.jogo / ".agents/skills/game-maestro/scripts/hooks.py"
        def guard(c):
            r = subprocess.run([sys.executable, str(h), "guard", "--tool", "opencode"], input=json.dumps({"command": c}), capture_output=True, text=True, encoding="utf-8")
            self.assertEqual((r.returncode, r.stderr), (0, ""))
            return r.stdout
        s = json.loads(guard("git add . && git commit -m x"))
        self.assertEqual(s["decision"], "ask")
        self.assertIn("carro ção.fbx", s["reason"])
        self.assertEqual(guard("git status"), "")
        (self.jogo / ".gitattributes").write_text("*.fbx filter=lfs diff=lfs merge=lfs -text\n", encoding="utf-8")
        self.assertEqual(guard("git add ."), "")

    def test_parte_nova_na_configuracao(self):
        """Quem atualiza ganha as partes novas do config.toml, sem perder o que escreveu."""
        self.instala()
        cfg = self.jogo / ".skills-jogo/config.toml"
        velho = cfg.read_text(encoding="utf-8").split("[agents]")[0].replace("max_programmers = 4", "max_programmers = 2")
        cfg.write_text(velho, encoding="utf-8")
        self.instala()
        novo = cfg.read_text(encoding="utf-8")
        self.assertTrue(novo.startswith(velho.rstrip()))
        self.assertEqual(novo.count("[agents]"), 1)
        self.assertIn("Configuração certa", self.script("config.py", "check"))
        self.instala()
        self.assertEqual(cfg.read_text(encoding="utf-8"), novo)

    def test_sons(self):
        """A lista sai das cenas, não perde o que foi preenchido, e acusa licença, arquivo e IA."""
        self.script("project.py", "init")
        cenas = self.jogo / "docs/design/story/scenes"
        cenas.mkdir(parents=True, exist_ok=True)
        beat = "## Beats\n| Beat | Player does | Story shows | Lines | Sound | Music | Seconds |\n|---|---|---|---|---|---|---|\n"
        (cenas / "S1.md").write_text(beat + "| B1 | a | b | | Vento, cabo esticando, tiro com silenciador (rua, noite) | calma | 5 |\n| B2 | a | b | | Silêncio, viola | viola entra | 5 |\n| B3 | a | b | | sem som | corta | 5 |\n", encoding="utf-8")
        (cenas / "S2.md").write_text(beat + "| B1 | a | b | | vento, cabo no limite | | 5 |\n", encoding="utf-8")
        s = self.solto("audio-direction/scripts/audio.py", "create", "--root", self.jogo)
        self.assertIn("7 som(ns) novo(s)", s)
        self.assertIn("cabo_esticando, cabo_no_limite", s)
        f = self.jogo / "docs/design/audio/sounds.csv"
        t = f.read_text(encoding="utf-8-sig")
        self.assertIn("vento,effect,,Vento,,S1; S2,", t)
        self.assertIn("viola,effect,", t)
        self.assertIn("viola_2,music,,viola,", t)
        self.assertIn('"tiro com silenciador (rua, noite)"', t)
        self.assertIn("calma,music,", t)
        # a pessoa junta os dois cabos em um som só
        t = "\n".join(x.replace("cabo esticando", "cabo esticando; cabo no limite") for x in t.splitlines() if not x.startswith("cabo_no_limite")) + "\n"
        # e acrescenta uma linha e uma coluna suas, em um Excel que salva com ponto e vírgula
        t = "\n".join(x + (",dono" if i == 0 else ",") for i, x in enumerate(t.splitlines())) + "\nmenu,effect,2,clique,,menu principal,,,,,,,,,idea,,Ana\n"
        linhas = list(csv.reader(t.splitlines()))
        with f.open("w", encoding="cp1252", newline="") as x:
            csv.writer(x, delimiter=";").writerows(linhas)
        self.assertIn("0 som(ns) novo(s), 7 no total", self.solto("audio-direction/scripts/audio.py", "create", "--root", self.jogo))
        self.assertIn("cabo esticando; cabo no limite,,S1; S2", f.read_text(encoding="utf-8-sig"))
        self.assertIn("clique,,menu principal,,,,,,,,,idea,,Ana", f.read_text(encoding="utf-8-sig"))
        cab = f.read_text(encoding="utf-8-sig").splitlines()[0]
        (self.jogo / "Assets").mkdir(exist_ok=True)
        (self.jogo / "Assets/v_01.wav").write_bytes(b"x")
        f.write_text(cab + "\nvento,effect,1,Vento,perigo,S1,2,,Assets/v_*.wav,library,Ana,CC BY-NC 4.0,,,ready,\ncabo,effect,1,cabo esticando,x,S1,,,Assets/v_*.wav,generated,,termos,,,temp,\n", encoding="utf-8")
        r = subprocess.run([sys.executable, AQUI / "skills" / "audio-direction/scripts/audio.py", "check", "--root", self.jogo], capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(r.returncode, 1)
        for x in ("não serve para jogo vendido", "pede 2 variações e tem 1", "falta o endereço", "diga em tool", "a decisão não foi tomada", "'cabo no limite' (S2) está na cena e fora da lista", "'calma' (S1)"):
            self.assertIn(x, r.stdout)
        self.assertIn("Provisório, gerado com IA", self.solto("audio-direction/scripts/audio.py", "credits", "--root", self.jogo))

    @unittest.skipUnless(shutil.which("ffmpeg"), "sem ffmpeg")
    def test_sons_de_partida(self):
        """Os roteiros saem iguais a cada vez, o motor fecha a repetição, e a emenda que muda de volume é acusada."""
        s = AQUI / "skills/audio-tools/scripts/starters.py"
        roda = lambda *a: subprocess.run([sys.executable, s, *map(str, a)], capture_output=True, text=True, encoding="utf-8")
        for n in ("wind", "metal_hit", "ui_deny"):
            self.assertEqual(roda("write", n, "--to", self.t / "a").returncode, 0)
            roda("write", n, "--to", self.t / "b")
            t = (self.t / "a" / f"{n}.jsonl").read_text(encoding="utf-8")
            self.assertEqual(t, (self.t / "b" / f"{n}.jsonl").read_text(encoding="utf-8"))
            self.assertTrue(all(isinstance(json.loads(x), dict) for x in t.splitlines() if not x.startswith("#")))
        r = roda("engine", "--rpm", 1400, "--load", .35, "--to", self.t / "a")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertNotIn("Aviso", self.solto("audio-direction/scripts/audio.py", "measure", self.t / "a/engine_1400.wav", "--loop"))
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "anoisesrc=d=6:a=0.5:r=48000:seed=3,volume='0.05+t/7':eval=frame", str(self.t / "sobe.wav")], check=True)
        self.assertIn("na emenda da repetição", self.solto("audio-direction/scripts/audio.py", "measure", self.t / "sobe.wav", "--loop"))
        self.assertNotEqual(roda("loop", self.t / "sobe.wav", self.t / "sobe.wav", "--length", 4).returncode, 0)
        self.assertEqual(roda("radio", self.t / "sobe.wav", self.t / "radio.wav").returncode, 0)

    def test_som_por_ia_so_com_a_configuracao(self):
        import install as instalar
        vale = instalar.config.ler(self.jogo)[0]
        self.assertNotIn("som-elevenlabs", instalar.pacotes("unity", vale))
        self.assertIn("som-elevenlabs", instalar.pacotes("unity", vale | {"audio.generative": "yes"}))
        self.assertIn("som-elevenlabs", instalar.pacotes("unity", vale | {"audio.generative": "effects"}))
        self.assertIn("cores", instalar.pacotes("unity", vale))

    @unittest.skipUnless(shutil.which("ffmpeg"), "sem ffmpeg")
    def test_medir_som(self):
        """Silêncio no começo, pico estourado e emenda que estala."""
        import math, struct, wave
        def som(nome, valores):
            with wave.open(str(self.jogo / nome), "wb") as w:
                w.setparams((1, 2, 48000, 0, "NONE", ""))
                w.writeframes(b"".join(struct.pack("<h", max(-32768, min(32767, int(v * 32767)))) for v in valores))
            return self.jogo / nome
        seno = lambda n, f, a: [a * math.sin(2 * math.pi * f * i / 48000) for i in range(n)]
        bom, ruim = som("bom.wav", seno(48000, 100, 0.4)), som("ruim.wav", [0] * 9600 + seno(48000 - 120, 100, 1.0))
        s = self.solto("audio-direction/scripts/audio.py", "measure", bom, "--loop")
        self.assertNotIn("Aviso", s)
        s = self.solto("audio-direction/scripts/audio.py", "measure", ruim, som("corte.wav", seno(47880, 100, 0.4)), "--loop", "--sheet", "nova/f.png", "--root", self.jogo)
        for x in ("200 ms de silêncio no começo", "estoura", "a emenda da repetição estala", "durações diferentes"):
            self.assertIn(x, s)
        self.assertTrue((self.jogo / "nova/f.png").stat().st_size > 1000)

    def test_achados_do_pedagio(self):
        """Pendência escrita de outro jeito, ligação quebrada, caminho refeito ao mover a cena e promessa fora do formato."""
        self.script("project.py", "init")
        d = self.jogo / "docs/design"
        (d / "maps").mkdir(parents=True, exist_ok=True)
        (d / "story/scenes").mkdir(parents=True, exist_ok=True)
        (d / "maps/mg.md").write_text("# Mapa\n", encoding="utf-8")
        (d / "game.md").write_text("# Jogo\n\n**A aprovar:** cor.\n\n## Peças (proposta)\n\n## Histórico\n\nIdeia velha (sugestão)\n\n### Mais\nX (sugestão)\n\n## Hoje\n\nVeja [mapa](maps/mg.md) e [nada](maps/rj.md).\n", encoding="utf-8")
        s = self.solto("game-maestro/scripts/docs.py", "pending", "--root", self.jogo)
        self.assertEqual(s.count("game.md:"), 2, s)
        s = self.script("project.py", "status")
        self.assertIn("design/game.md -> maps/rj.md", s)
        self.assertNotIn("-> maps/mg.md", s)
        (d / "story/story.md").write_text("# H\n\n| Character | Wants | Voice |\n|---|---|---|\n| Ana | a | b |\n\n| Scene | Level | Who | Wants | Obstacle | Before | After | Link | Promises |\n|---|---|---|---|---|---|---|---|---|\n| S1 | 1 | Ana | [m](../maps/mg.md) | b | c | d | start | |\n\nVeja [cena](scenes/S1.md).\n\n### Da campanha\n\n| Campanha | Plantada | Resolvida |\n|---|---|---|\n| X | S1 | GO |\n", encoding="utf-8")
        (d / "story/scenes/S1.md").write_text("# S1\n\nMarco em `../../maps/mg.md`, e `../../maps/nada.md`. Veja `../lines.csv`.\n", encoding="utf-8")
        self.assertIn("começa por 'Campanha' parece de promessas", self.solto("gd-story/scripts/story.py", "check", "--root", self.jogo))
        self.assertIn("testar com pessoas o que já está escrito", self.script("project.py", "status"))
        self.solto("gd-story/scripts/story.py", "episode", "E1", "--root", self.jogo)
        s = (d / "story/episodes/E1/scenes/E1-S1.md").read_text(encoding="utf-8")
        self.assertIn("`../../../../maps/mg.md`", s)
        self.assertIn("`../../maps/nada.md`", s)
        self.assertIn("`../lines.csv`", s)
        self.assertIn("(episodes/E1/scenes/E1-S1.md)", (d / "story/story.md").read_text(encoding="utf-8"))
        self.assertIn("(../../../maps/mg.md)", (d / "story/episodes/E1/episode.md").read_text(encoding="utf-8"))
        (d / "game.md").write_text("# Prehistoric Park\n\nA aprovar: cor\n\n## Centro histórico\n\n| Peça | a aprovar |\n\nO carro aguarda aprovação do Detran. Um pedido (proposta de casamento).\n\nÀ espera da aprovação de alguém.\n\n[a](<maps/meu mapa.md>) [c](maps/a(1).md) `[x](y.md)`\n", encoding="utf-8")
        for n in ("meu mapa", "a(1)"):
            (d / f"maps/{n}.md").write_text("# X\n", encoding="utf-8")
        s = self.solto("game-maestro/scripts/docs.py", "pending", "--root", self.jogo)
        self.assertEqual(s.count("game.md:"), 3, s)
        self.assertNotIn("design/game.md ->", self.script("project.py", "status"))

    def test_nomes_dos_agentes(self):
        """O nome vem da configuração, não repete, e o registro guarda o id."""
        self.instala()
        cfg = self.jogo / ".skills-jogo/config.toml"
        self.assertIn('game-reviewer = "Rita"', cfg.read_text(encoding="utf-8"))
        cfg.write_text(cfg.read_text(encoding="utf-8").replace('"Rita"', '"Dona Clara"').replace('"Otto"', '""'), encoding="utf-8")
        s = self.script("config.py", "show")
        self.assertIn('agents.game-reviewer = "Dona Clara"', s)
        self.script("project.py", "init")
        (self.jogo / "docs/design/art/styles").mkdir(parents=True)
        (self.jogo / "docs/design/art/styles/a.png").write_bytes(b"x" * 30000)
        self.assertIn("docs/design/art/styles", self.script("project.py", "status"))
        self.script("work.py", "add", "Estilos", "--files", "docs/design/art/styles", "--by", "nina x3", "--checked", "Gil")
        self.assertNotIn("Sem registro", self.script("project.py", "status"))
        self.assertIn("game-artist x3,game-art-reviewer", next((self.jogo / "docs/versions").glob("*/work.csv")).read_text(encoding="utf-8"))
        cfg.write_text(cfg.read_text(encoding="utf-8").replace('"Téo"', '"Nina"'), encoding="utf-8")
        self.assertIn("o mesmo nome de", self.script("config.py", "check", ok=False))

    def test_opencode(self):
        """O plugin entra com os lembretes, sai com eles, e o hook decide no formato dele."""
        self.instala("--para", "opencode")
        js, regra = self.jogo / ".opencode/plugins/game-skills.js", self.jogo / ".opencode/rules/game-code.md"
        self.assertTrue(js.is_file() and regra.is_file())
        h = self.jogo / ".agents/skills/game-maestro/scripts/hooks.py"
        def guard(**d):
            r = subprocess.run([sys.executable, str(h), "guard", "--tool", "opencode"], input=json.dumps(d), capture_output=True, text=True, encoding="utf-8")
            self.assertEqual((r.returncode, r.stderr), (0, ""))
            return json.loads(r.stdout)["decision"] if r.stdout.strip() else None
        self.assertEqual(guard(files=["Assets/a.unity", "Assets/a.cs.meta"]), "deny")
        self.assertEqual(guard(files=["Assets/a.unity"]), "ask")
        self.assertIsNone(guard(files=["Assets/a.cs"]))
        self.assertEqual(guard(command="git stash", sub=True), "deny")
        self.instala("--sem-hooks")
        self.assertIsNone(guard(command="git push --force"))
        self.assertEqual(guard(files=["Assets/a.cs.meta"]), "deny")  # a proteção é das rules
        self.instala("--sem-hooks", "--sem-rules")
        self.assertFalse(js.exists() or regra.exists())

    def test_prototipo_e_sugestoes(self):
        """O status lê o BRIEF.md, compara com a dúvida que mata, conta sugestões e avisa de imagem demais."""
        self.script("project.py", "init")
        st = lambda: self.script("project.py", "status")
        g = self.jogo / "docs/design/game.md"
        g.parent.mkdir(exist_ok=True)
        g.write_text("O marcado com **(sugestão)** falta aprovar.\n\n## Dúvida que mata (sugestão)\nSe recolher for sempre melhor, não funciona.\n\n## Técnico\n3D **(sugestão)**. Mouse.\n", encoding="utf-8")
        self.assertIn("Fazer o protótipo da dúvida que mata", st())
        b = self.jogo / "prototypes/fase-1/BRIEF.md"
        b.parent.mkdir(parents=True)
        b.write_text("# P\n\nQUESTION:   A pessoa muda a defesa?\nRESULT:     pendente. Falta o teste\n", encoding="utf-8")
        s = st()
        self.assertIn("Ver se prototypes/fase-1 testa a dúvida que mata", s)
        self.assertIn("A dúvida que mata: 'Se recolher", s)
        self.assertIn("pergunta: 'A pessoa muda a defesa?'", s)
        self.assertIn("2 sugestão(ões), em design/game.md (2)", s)
        self.assertIn("design/game.md:7 3D", self.script("docs.py", "pending"))
        t = b.read_text(encoding="utf-8")
        b.write_text(t + "KILLER: yes\n", encoding="utf-8")
        self.assertIn("Testar com pessoas o protótipo prototypes/fase-1", st())
        for quase in ("provisório. Falta alguém jogar", "ainda sem teste", "simulado, 9 de 12", ""):  # nada disso é resposta
            b.write_text(t.replace("pendente. Falta o teste", quase) + "KILLER: yes\n", encoding="utf-8")
            self.assertIn("falta a resposta", st(), quase)
        b.write_text(t + "KILLER: no\n", encoding="utf-8")
        s = st()
        self.assertIn("não testa a dúvida que mata", s)
        self.assertIn("Fazer o protótipo da dúvida que mata", s)
        self.assertNotIn("É a mesma?", s)
        b.write_text(t.replace("pendente. Falta o teste", "4 de 5 mudaram") + "KILLER: yes\n", encoding="utf-8")
        self.assertIn("mudar phase para plan", st())
        (self.jogo / "docs/design/a.png").write_bytes(b"0" * 6_000_000)
        self.assertIn("docs/ tem 6 MB em 1 imagens", st())

    def test_busca_sem_certeza(self):
        """Pedidos do dia a dia, e quando não sabe, a busca diz e aponta a lista de nomes."""
        for q, s in (("teste com pessoas", "gd-playtest"), ("protótipo rápido", "prototype-fast"), ("quebrou do nada", "game-fix"), ("código C# ruim", "code-quality-csharp"), ("por onde começo", "game-maestro"), ("daltonismo", "color-check"), ("falta dinheiro", "gd-economy")):
            saida = self.script("route.py", "search", q, "--engine", "unity")
            self.assertTrue(s in saida, f"{q}: {saida}")
        self.assertIn("route.py names", self.script("route.py", "search", "xilofone roxo voador", "--engine", "unity"))

    def test_busca_do_dia_a_dia(self):
        """Pedidos que caíam em outra skill ou em nada. A primeira resposta precisa ser a certa, nas duas engines."""
        pedidos = {
            "publicar no google play": "store-mobile",
            "app store iphone": "store-mobile",
            "publicar no nintendo switch": "game-platforms",
            "controle de versao git": "game-teamwork",
            "build automatica": "game-teamwork",
            "backup do projeto": "game-teamwork",
            "animacao de personagem 3d": "art-animation-3d",
            "animacao de ataque 3d": "art-animation-3d",
            "abrir empresa": "game-business",
            "arrumar publisher": "game-business",
            "contratar artista": "game-business",
            "menu de trapacas para testar": "game-debug-tools",
            "ferramenta no editor": "game-debug-tools",
            "suporte a mods": "game-mods",
            "jogo para celular": "gd-mobile",
            "steam deck": "game-platforms",
            "eventos ao vivo": "game-live",
            "quanto custa fazer o jogo": "game-business",
            "encerrar o jogo": "game-closing",
            "classificacao indicativa": "game-business",
            "jogo no navegador": "game-platforms",
            "ranking online": "game-live",
            "notarizar no mac": "game-platforms",
            "pular de fase para testar": "game-debug-tools",
            "conflito na cena": "game-teamwork",
            "desligar o servidor": "game-closing",
            "controles de toque": "gd-mobile",
            "personagem sem peso no golpe": "art-animation-3d",
            "jogador criar fase": "game-mods",
            "ferrugem nos carros": "art-tools-3d art-direction-3d",
            "pintar textura no modelo": "art-tools-3d",
            "artcraft para 3d": "art-tools-3d",
            "gestao de prototipos": "game-prototypes",
            "prototipo aprovado": "game-prototypes",
            "passar o prototipo para a unity": "game-prototypes",
            "programa de pixel art": "art-tools-2d art-pixel",
            "acesso antecipado": "game-release",
            "dois programadores na mesma cena": "game-teamwork",
            "console de comandos": "game-debug-tools",
            "pausar o projeto por uns meses": "game-closing",
            "boneco escorregando no chao": "art-animation-3d",
            "evento de natal": "game-live",
            "desistir do projeto": "game-closing",
            "pausar o jogo": "game-systems-common game-task",
            "jogo travando": "game-fix",
            "teste com amigos": "gd-playtest",
            "menu de depuracao": "game-debug-tools",
            "dinheiro por inimigo": "gd-economy",
            "carros duros": "art-animation-3d",
            "animar inimigo 2d": "art-animation-2d",
            "publicar na steam": "store-steam",
            "lancar versao": "game-release",
            "preco do jogo": "gd-economy",
            "testar com pessoas": "gd-playtest",
            "publicar no xbox": "store-xbox",
            "fase chata": "gd-level-design gd-levels-2d gd-difficulty",
            "carro nao anda na ladeira": "game-systems-3d",
            "dinheiro sobrando": "gd-economy",
            "instalar unity": "game-tools",
            "erro no jogo": "game-fix",
            "conquistas": "game-systems-common",
            "proxima versao": "game-improve game-release game-milestones",
        }
        erros = []
        for engine in ("unity", "unreal"):
            for pedido, certas in pedidos.items():
                saida = self.script("route.py", "search", pedido, "--engine", engine)
                achadas = [x.split()[1] for x in saida.splitlines() if x.startswith(("call", "read"))]
                if not achadas or achadas[0] not in certas.split():
                    erros.append(f"{engine}, {pedido}: {achadas}")
        self.assertFalse(erros, "\n".join(erros))

    def test_gestao_de_prototipos(self):
        """Lista todos, aceita substituído, cobra a passagem do aprovado e acha pasta sem ficha, também na produção."""
        self.script("project.py", "init", "--track", "fast", "--engine", "Unity 6000.7")
        self.script("project.py", "new", "task", "Preço da rajada")
        base = self.jogo / "Assets/Prototypes"
        def ficha(nome, resto):
            (base / nome).mkdir(parents=True, exist_ok=True)
            (base / nome / "BRIEF.md").write_text(f"# {nome}\nQUESTION: É bom?\nKILLER: no\n{resto}", encoding="utf-8")
        ficha("velho", "RESULT: pending\nREPLACED BY: Assets/Prototypes/novo\n")
        ficha("novo", "RESULT: 2026-12-31, keep, 3 de 5\n")
        ficha("morto", "RESULT: 2026-12-31, kill\n")
        (base / "estilos").mkdir()
        (base / "estilos/cena.txt").write_text("x")
        s = self.script("project.py", "prototypes")
        for trecho in ("replaced  Assets/Prototypes/velho", "keep      Assets/Prototypes/novo", "kill      Assets/Prototypes/morto", "sem ficha Assets/Prototypes/estilos", "falta a tabela Handoff"):
            self.assertIn(trecho, s)
        estado = self.jogo / "docs/STATUS.md"
        estado.write_text(re.sub(r"^phase: .*", "phase: build", estado.read_text(encoding="utf-8"), flags=re.M), encoding="utf-8")
        s = self.script("project.py", "status")
        self.assertIn("novo foi aprovado", s)
        self.assertIn("Protótipo sem BRIEF.md: Assets/Prototypes/estilos", s)
        self.assertNotIn("velho: falta a resposta", s)
        tabela = "RESULT: 2026-12-31, keep\n\n## Handoff\n| What | Value | Where it goes |\n|---|---|---|\n| Preço | 45 | T001 |\n| Painel | cinza | dropped |\n| Brecha | aberta | {} |\n"
        ficha("novo", tabela.format("T099"))
        self.assertIn("ainda não tem lugar no jogo: Brecha (", self.script("project.py", "status"))
        ficha("novo", tabela.format("docs/STATUS.md"))
        self.assertNotIn("foi aprovado, e o que", self.script("project.py", "status"))
        self.assertIn("completa, 3 linha(s)", self.script("project.py", "prototypes"))
        ficha("velho", "RESULT: pending\nREPLACED BY: Assets/Prototypes/sumiu\n")
        self.assertIn("que não existe", self.script("project.py", "status"))
        ficha("velho", "RESULT: pending\nREPLACED BY: none\n")
        self.assertIn("open      Assets/Prototypes/velho", self.script("project.py", "prototypes"))
        # A tarefa que recebeu a passagem continua valendo depois que a versão dela fecha
        ficha("novo", tabela.format("T001"))
        ficha_t = next((self.jogo / "docs/versions").rglob("T001-*.md"))
        ficha_t.write_text(re.sub(r"^status: .*", "status: cancelled", ficha_t.read_text(encoding="utf-8"), flags=re.M), encoding="utf-8")
        self.script("project.py", "version", "v0.2.0")
        self.assertNotIn("foi aprovado, e o que", self.script("project.py", "status"))

    def test_texturas_com_as_cores_do_jogo(self):
        s = "art-tools-3d/scripts/textures.py"
        self.assertIn("não achei cores", self.solto(s, "palette", "--root", self.jogo, ok=False))
        arte = self.jogo / "docs/design/art.md"
        arte.parent.mkdir(parents=True, exist_ok=True)
        arte.write_text("| Papel | Cor | Sombra |\n|---|---|---|\n| Mão Dupla (aliados) | `#2c94c6` | `#1c74a2` |\n| Chão | `#cf8f4c` | |\n", encoding="utf-8")
        self.assertIn("3 cores", self.solto(s, "palette", "--root", self.jogo))
        t = (self.jogo / "art/palette.gpl").read_text(encoding="utf-8")
        self.assertTrue(t.startswith("GIMP Palette\n"))
        self.assertIn(" 44 148 198\tMão Dupla\n", t)
        # Programa de mentira: grava o que recebeu e escreve um mapa
        falso = self.t / "falso.py"
        falso.write_text("import sys, json, pathlib\na = sys.argv[2:]\n"
            "if a[0] == 'info':\n    print(json.dumps({'textureSets': ['Body', 'Tire', 'Glass']}))\n"
            "elif a[0] == 'batch' and pathlib.Path('falhe').exists():\n    sys.exit(1)\n"
            "elif a[0] == 'batch':\n    r = json.loads(pathlib.Path(a[1]).read_text(encoding='utf-8')); pathlib.Path(r['save']).write_text('x'); print('{\"failed\": null}')\n"
            "elif a[0] == 'export':\n    (pathlib.Path(a[2]) / 'm.png').write_text(' '.join(a))\n", encoding="utf-8")
        prog = self.t / ("texturecraft-cli.cmd" if os.name == "nt" else "texturecraft-cli")
        prog.write_text(f'@"{sys.executable}" "{falso}" %*\r\n' if os.name == "nt" else f'#!/bin/sh\nexec "{sys.executable}" "{falso}" "$@"\n')
        prog.chmod(0o755)
        cmd = (s, "paint", "builtin:crate", "--base", "mao dupla", "--dust", "Chão", "--state", "wrecked", "--hard", "--part", "tire=#26242a", "--part", "Glass=skip", "--program", prog, "--root", self.jogo)
        (self.jogo / "Packages").mkdir(exist_ok=True)
        (self.jogo / "Packages/manifest.json").write_text('{"dependencies": {"com.unity.render-pipelines.universal": "17.0.0"}}')
        self.assertIn("1 mapas para unity-urp", self.solto(*cmd))
        r = json.loads((self.jogo / "art/textures/crate_wrecked.json").read_text(encoding="utf-8"))
        camadas = [p["params"]["color"] for p in r["steps"] if p["id"] == "layer.add.fill"]
        self.assertEqual(camadas, ["#2c94c6", "#8a4b2a", "#8a4b2a", "#cf8f4c", "#26242a", "#cf8f4c"])
        self.assertEqual([p["params"]["ts"] for p in r["steps"] if p["id"] == "textureSet.select"], [0, 1])  # o vidro fica como veio
        self.assertEqual(sum(p["id"] == "effect.add.levels" for p in r["steps"]), 4)
        self.assertIn("já existe", self.solto(*cmd, ok=False))
        self.assertIn("pickup2_wrecked: 1 mapas", self.solto(*cmd, "--name", "pickup2"))  # outra gangue, mesmo modelo
        projeto = self.jogo / "art/textures/crate_wrecked.tcraft"
        projeto.write_text("pintado à mão", encoding="utf-8")
        (self.jogo / "falhe").write_text("")
        self.solto(*cmd, "--replace", ok=False)
        self.assertEqual(projeto.read_text(encoding="utf-8"), "pintado à mão")
        (self.jogo / "falhe").unlink()
        self.assertIn("não tem a parte roda", self.solto(*cmd, "--name", "x", "--part", "Roda=skip", ok=False))
        for ruim in ("", "日本", "a"):
            self.assertIn("não está em", self.solto(s, "paint", "builtin:crate", "--base", ruim, "--program", prog, "--root", self.jogo, ok=False))
        self.assertIn("não está em", self.solto(s, "paint", "builtin:crate", "--base", "roxo", "--engine", "unreal", "--program", prog, "--root", self.jogo, ok=False))

    def test_servidores_mcp(self):
        """Liga em cada agente, respeita o que é da pessoa, atualiza, desliga e remove sem deixar rastro."""
        import install
        vale = config.ler(self.jogo)[0]
        self.assertEqual(install.servidores(vale, None)[0].get("meshmind"), None)  # sem as skills, sem o servidor
        self.assertTrue(any("MeshMind@abc" in x for x in install.servidores(vale, "abc")[0]["meshmind"]))
        self.assertTrue(install.opencode_novo({"mcp": {"servers": {}}, "x": 1}))
        self.assertFalse(install.opencode_novo({"mcp": {"outro": {"type": "local"}}}))
        falso = self.t / "tc"
        falso.write_text("x")
        os.environ["TEXTURECRAFT_CLI"] = str(falso)
        self.addCleanup(os.environ.pop, "TEXTURECRAFT_CLI", None)
        meu = {"mcpServers": {"meu": {"command": "x"}, "materialcraft": {"command": "outro"}}}
        (self.jogo / ".mcp.json").write_text(json.dumps(meu))
        antigo = {"mcp": {"outro": {"type": "local", "command": ["y"]}}}
        (self.jogo / "opencode.json").write_text(json.dumps(antigo))
        s = self.instala("--para", "todos")
        self.assertIn("Servidores MCP: texturecraft", s)
        self.assertTrue((self.jogo / "art").is_dir())
        d = json.loads((self.jogo / ".mcp.json").read_text(encoding="utf-8"))["mcpServers"]
        self.assertEqual(d["texturecraft"]["args"], ["mcp", "--headless", "--automation-read-root", "art", "--automation-write-root", "art"])
        self.assertEqual((d["meu"], d["materialcraft"]), ({"command": "x"}, {"command": "outro"}))
        o = json.loads((self.jogo / "opencode.json").read_text(encoding="utf-8"))["mcp"]
        self.assertEqual((o["texturecraft"]["type"], o["texturecraft"]["command"][1], o["outro"]["command"]), ("local", "mcp", ["y"]))
        a = json.loads((self.jogo / ".agents/mcp_config.json").read_text(encoding="utf-8"))["mcpServers"]["texturecraft"]
        self.assertEqual((a["timeoutSeconds"], o["texturecraft"]["timeout"]), (600, 600000))
        self.assertNotIn("env", a)
        self.assertEqual((a["cwd"], a["args"][3], a["args"][5]), (str(self.jogo), str(self.jogo / "art"), str(self.jogo / "art")))
        self.assertIn(".agents/mcp_config.json", (self.jogo / ".gitignore").read_text(encoding="utf-8").splitlines())
        self.assertIn("MCP em .mcp.json: texturecraft", self.roda("--conferir"))
        antes = self.foto()
        self.instala()
        self.assertEqual(antes[".mcp.json"], self.foto()[".mcp.json"])
        d["texturecraft"]["args"].append("--threads")  # a pessoa mudou: não é mais do instalador
        (self.jogo / ".mcp.json").write_text(json.dumps({"mcpServers": d}))
        self.assertIn("texturecraft em .mcp.json, que você editou", self.instala())
        self.instala("--sem-mcp")
        self.assertIn("--threads", (self.jogo / ".mcp.json").read_text(encoding="utf-8"))
        self.assertFalse((self.jogo / ".agents/mcp_config.json").exists())
        self.assertEqual(json.loads((self.jogo / "opencode.json").read_text(encoding="utf-8")), antigo)
        self.assertNotIn("Servidores MCP", self.instala())  # a escolha fica
        self.assertIn("Servidores MCP: texturecraft", self.instala("--com-mcp"))
        self.roda("--remover", "--sim")
        self.assertEqual(json.loads((self.jogo / "opencode.json").read_text(encoding="utf-8")), antigo)
        (self.jogo / ".mcp.json").write_text("{ quebrado")
        self.assertIn("não entendi .mcp.json", self.instala("--para", "claude"))
        self.assertEqual((self.jogo / ".mcp.json").read_text(), "{ quebrado")

    def test_mcp_do_meshmind(self):
        """Uma hora por ferramenta, e os ajustes deste computador só no arquivo que fica fora do git."""
        import install
        for k, v in (("MESHMIND_UNIRIG_CWD", "/x/UniRig"), ("MESHMIND_ALLOW_EXEC_PYTHON", "1")):
            os.environ[k] = v
            self.addCleanup(os.environ.pop, k, None)
        i = install.Instalador(self.jogo, False)
        i.antes = {}
        i.por_mcp(["claude", "opencode", "agy"], {"meshmind": ["uvx", "meshmind", "serve"]})
        le = lambda f: json.loads((self.jogo / f).read_text(encoding="utf-8"))
        a = le(".agents/mcp_config.json")["mcpServers"]["meshmind"]
        self.assertEqual((a["timeoutSeconds"], a["env"]), (3600, {"MESHMIND_UNIRIG_CWD": "/x/UniRig"}))
        self.assertEqual(set(le(".mcp.json")["mcpServers"]["meshmind"]), {"command", "args"})
        o = le("opencode.json")["mcp"]
        t = o["servers"]["meshmind"]["timeout"] if "servers" in o else o["meshmind"]["timeout"]
        self.assertIn(t, (3600000, {"catalog": 3600000, "execution": 3600000}))
        (self.jogo / "opencode.json").write_text('{"mcp": {"servers": {}}}', encoding="utf-8")  # quem já usa o formato da versão 2
        i.por_mcp(["opencode"], {"meshmind": ["uvx", "meshmind", "serve"]})
        self.assertEqual(le("opencode.json")["mcp"]["servers"]["meshmind"]["timeout"], {"catalog": 3600000, "execution": 3600000})

    def test_origem_dos_modelos(self):
        """Modelo sem licença para vender não passa, e a lista diz o que tem IA."""
        import hashlib
        import struct
        g = {"asset": {"version": "2.0"}, "scene": 0, "scenes": [{"nodes": [0]}], "nodes": [{"mesh": 0, "name": "SK_Lobo"}],
             "meshes": [{"primitives": [{"attributes": {"POSITION": 0, "NORMAL": 0, "TEXCOORD_0": 0, "JOINTS_1": 0}}]}],
             "accessors": [{"count": 3, "min": [-1, 0, -1], "max": [1, 2, 1]}]}
        j = json.dumps(g).encode()
        j += b" " * (-len(j) % 4)
        pasta = self.t / "art/lobo"
        pasta.mkdir(parents=True)
        m = pasta / "SK_Lobo.glb"
        m.write_bytes(struct.pack("<4sIIII", b"glTF", 2, 20 + len(j), len(j), 0x4E4F534A) + j)
        r = {"license": "CC-BY-4.0", "commercial_safe": True, "asset_sha256": hashlib.sha256(m.read_bytes()).hexdigest(),
             "sources": [{"kind": "neural", "backend": "unirig", "license": "MIT"}, {"kind": "clip", "license": "mixamo"}]}
        f = pasta / "SK_Lobo.glb.provenance.json"
        f.write_text(json.dumps(r))
        s = self.solto("art-import-3d/scripts/check_model.py", str(m))
        for x in ("mais de 4 ossos por vértice", "Feito com IA: unirig", "vai nos créditos", "repositório público"):
            self.assertIn(x, s)
        s = self.solto("art-import-3d/scripts/check_model.py", "--origins", str(self.t / "art"))
        self.assertIn("feito com IA generativa: SK_Lobo.glb", s)
        f.write_text(json.dumps(r | {"commercial_safe": False, "asset_sha256": "0"}))
        s = self.solto("art-import-3d/scripts/check_model.py", str(m), ok=False)
        self.assertIn("sem licença confirmada", s)
        self.assertIn("mudou depois do registro", s)
        f.write_text("{")
        self.assertIn("não entendi o registro", self.solto("art-import-3d/scripts/check_model.py", "--origins", str(self.t / "art"), ok=False))

    def test_hook_de_ia_no_3d(self):
        sys.path.insert(0, str(AQUI / "skills/game-maestro/scripts"))
        import hooks
        vale = config.ler(self.jogo)[0]
        h = lambda f, v, **a: (hooks.julgar_3d(f, a, vale | {"art.generative_3d": v}) or [None])[0]
        gera, osso = "mcp__meshmind__neural_generate_asset", "meshmind_neural_rig_mesh"
        self.assertEqual([h(gera, v) for v in ("ask", "no", "rig", "yes")], ["ask", "deny", "deny", None])
        self.assertEqual([h(osso, v) for v in ("ask", "no", "rig", "yes")], ["ask", "deny", None, None])
        self.assertEqual(h(gera, "yes", accept_restricted_license=True), "ask")
        self.assertIsNone(h("mcp__meshmind__neural_list_backends", "no"))
        for c, abre in (("python run.py --config unirig", False), ("python UniRig/run.py", True), ("bash launch/inference/generate_skeleton.sh", True),
                        ("cd UniRig && nohup bash /x/UniRig/launch/generate_skin.sh", True), ("kimodo_gen 'a person walks'", True),
                        ("uvx meshmind gpu run -- python UniRig/run.py", False), ("pip install kimodo", False), ("git clone https://x/UniRig", False),
                        ("python -m kimodo.demo", True), ("cat unirig.py", False)):
            self.assertEqual(hooks.julgar(c, False, vale) is not None, abre, c)
        self.assertIsNone(hooks.julgar("kimodo_gen x", False, vale | {"hooks.models": False}))

    def test_custo_do_jogo(self):
        base = ("game-business/scripts/cost.py", "--hours", "100", "--price", "10", "--discount", "0", "--vat", "0", "--refunds", "0", "--store", "30", "--tax", "0", "--sold", "1000")
        s = self.solto(*base, "--rate", "50", "--expenses", "1000")
        for trecho in ("Pagam o bolso: 143 cópias", "Pagam também as horas: 858", "1000 cópias: R$ 6.000", "R$ 60,00 por hora"):
            self.assertIn(trecho, s)
        # 7 por cópia. A publicadora fica com tudo até recuperar 700 (100 cópias), e depois com 40%: 700 + 900 x 4,20
        s = self.solto(*base, "--share", "40", "--advance", "700")
        self.assertIn("em 100 cópias. Até lá você não recebe mais nada", s)
        self.assertIn("1000 cópias: R$ 4.480", s)
        self.assertIn("R$ 29,90", self.solto("game-business/scripts/cost.py", "--hours", "1", "--price", "29,90"))
        self.assertIn("R$ 6.000 do bolso", self.solto(*base, "--expenses", "6.000"))  # seis mil, e não seis
        self.assertIn("R$ 99,90", self.solto("game-business/scripts/cost.py", "--hours", "1", "--price", "99.90"))
        for ruim in (("--tax", "120"), ("--expenses", "inf"), ("--price", "nan"), ("--price", "0")):
            saida = self.solto(*base, *ruim, ok=False)
            self.assertNotIn("Traceback", saida)

    def test_menu_de_testes_some_da_versao_final(self):
        """Tudo que faz alguma coisa fica entre #if e #endif, e o resto são chamadas que o compilador tira."""
        t = (AQUI / "skills/game-debug-tools/assets/unity/DebugMenu.cs").read_text(encoding="utf-8")
        final, fora = [], True
        for linha in t.splitlines():
            if linha.startswith("#if UNITY_EDITOR"):
                fora = False
            elif linha.startswith(("#else", "#endif")):
                fora = True
            elif fora:
                final.append(linha)
        final = "\n".join(final)
        self.assertNotIn("MonoBehaviour", final)
        self.assertNotIn("OnGUI", final)
        self.assertIn("public static bool Used => false;", final)  # quem pergunta precisa compilar na versão final
        self.assertEqual(final.count("public static void"), final.count('[Conditional("UNITY_EDITOR"), Conditional("DEVELOPMENT_BUILD")]'))

    def test_ordem_livre(self):
        """Quando o jogador escolhe a ordem, vale o caminho mais curto, e ordem livre não vira erro à toa."""
        d = self.jogo / "docs/design/story"
        def historia(eps, promessas, textos=None, coluna="After"):
            shutil.rmtree(d, ignore_errors=True)
            (d / "episodes").mkdir(parents=True)
            linhas = "".join(f"| {n} | t | {a} |\n" for n, a in eps)
            (d / "story.md").write_text("# H\n\n| Character | Wants | Voice |\n|---|---|---|\n| Ana | x | y |\n\n"
                f"| Episode | Title | {coluna} |\n|---|---|---|\n{linhas}\n| Promise | Kind | What | Planted | Paid |\n|---|---|---|---|---|\n"
                + "".join(f"| {p} | {k} | x | {a} | {b} |\n" for p, k, a, b in promessas), encoding="utf-8")
            for i, (n, a) in enumerate(eps):
                (d / f"episodes/{n}/scenes").mkdir(parents=True)
                liga = "start" if not i or coluna == "After" and not a else "but"
                (d / f"episodes/{n}/episode.md").write_text("| Scene | Level | Who | Wants | Obstacle | Before | After | Link | Promises |\n|---|---|---|---|---|---|---|---|---|\n"
                    f"| {n}-S1 | 1 | Ana | a | b | c | d | {liga} | |\n| {n}-S2 | 1 | Ana | a | b | c | d | but | |\n", encoding="utf-8")
                if textos and n in textos:
                    (d / f"episodes/{n}/scenes/{n}-S1.md").write_text(textos[n], encoding="utf-8")
        def diz(ok=True, script="story.py"):
            return self.solto(f"gd-story/scripts/{script}", "check", "--root", self.jogo, ok=ok)
        rede = [("E1", ""), ("E2", "E1"), ("E3", "E1"), ("E4", "E2 or E3"), ("E5", "E2, E3")]
        historia(rede, [("P1", "setup", "E1", "E3-S1"), ("P2", "setup", "E2-S1, E3-S2", "E4-S1"), ("P3", "twist", "E1-S1, E2-S1, E3-S1", "E5"), ("P4", "setup", "E4-S1", "E4")])
        diz()
        historia(rede, [("P1", "setup", "E2-S1", "E3-S1")])
        self.assertIn("chega a E3-S1 sem ter visto", diz(ok=False))
        historia(rede, [("P1", "setup", "E2-S1", "E4-S1")])
        self.assertIn("chega a E4-S1 sem ter visto", diz(ok=False))
        historia(rede, [("P1", "twist", "E1-S1, E2-S1, E3-S1", "E4-S1")])
        self.assertIn("2 pista(s) antes dela no caminho mais curto", diz(ok=False))
        historia(rede, [("P1", "setup", "E4-S1", "E1-S1")])
        self.assertIn("paga antes de ser plantada", diz(ok=False))
        historia([("E1", ""), ("E2", "")], [("P1", "setup", "E1", "E1-S2")])  # dois começos
        diz()
        historia([("E1", "E2"), ("E2", "E1")], [])
        self.assertIn("ninguém consegue chegar a E1, E2", diz(ok=False))
        historia([("E1", ""), ("E2", "E1 or E3"), ("E3", "E1 or E2")], [("P1", "setup", "E1", "E3")])  # um hub dá voltas, e vale
        diz()
        historia([("E1", ""), ("E2", "E1, not E3"), ("E3", "E1, not E2"), ("E4", "E2 or E3")], [("P1", "setup", "E2", "E4")])
        self.assertIn("chega a E4 sem ter visto", diz(ok=False))
        historia([("E1", ""), ("E2", "E1, not E3"), ("E3", "E1"), ("E4", "E2, E3")], [])
        self.assertIn("ninguém consegue chegar a E4", diz(ok=False))
        historia([("E1", ""), ("E2", "E1, not E3"), ("E3", "E1")], [("P1", "setup", "E2", "E3")])
        self.assertIn("paga antes de ser plantada", diz(ok=False))
        historia([("E1", ""), ("e2", "E1")], [])
        self.assertIn("'e2' precisa ser em maiúsculas", diz(ok=False))
        historia([("E1", "")], [])
        (d / "episodes/E7").mkdir()
        self.assertIn("só com notas: E7", diz())
        historia([("E1", ""), ("E2", "E9")], [])
        self.assertIn("não existe o episódio E9", diz(ok=False))
        historia([("E1", ""), ("E2", "")], [("P1", "setup", "E1-S1", "E2-S1")], coluna="Status")  # sem After, a ordem da tabela
        diz()
        # Escolha dentro da história curta, com a coluna From
        def ramos(planta, paga, volta="S2 or S3", tipo="setup"):
            shutil.rmtree(d, ignore_errors=True)
            d.mkdir(parents=True)
            cenas = "".join(f"| {s} | {de} | Ana | a | b | c | d | {'start' if s == 'S1' else 'but'} |\n" for s, de in (("S1", ""), ("S2", "S1"), ("S3", "S1"), ("S4", volta), ("S5", "")))
            (d / "story.md").write_text("| Character | Wants | Voice |\n|---|---|---|\n| Ana | x | y |\n\n| Scene | From | Who | Wants | Obstacle | Before | After | Link |\n|---|---|---|---|---|---|---|---|\n"
                + cenas + f"\n| Promise | Kind | What | Planted | Paid |\n|---|---|---|---|---|\n| P1 | {tipo} | x | {planta} | {paga} |\n", encoding="utf-8")
        for a, b in (("S1", "S5"), ("S2, S3", "S4"), ("S4", "S5")):
            ramos(a, b)
            diz()
        ramos("S2", "S4")
        self.assertIn("chega a S4 sem ter visto", diz(ok=False))
        ramos("S2", "S3")  # caminhos que se excluem
        self.assertIn("paga antes de ser plantada", diz(ok=False))
        ramos("S1, S2, S3", "S5", tipo="twist")
        self.assertIn("2 pista(s) antes dela no caminho mais curto", diz(ok=False))
        ramos("S1", "S5", volta="S9")
        self.assertIn("em From, não existe neste episódio a cena S9", diz(ok=False))
        # Dia, fato e estado do jogo, conforme a ordem
        cena = "- when: {}\n- who: Ana\n- reads: {}\n- writes: {}\n\n| Fact | Learned by | Used by |\n|---|---|---|\n| F1 | {} | {} |\n"
        def livro(eps, **t):
            historia(eps, [], {n: cena.format(*x) for n, x in t.items()})
            (d / "bible.md").write_text("| Fact | Truth | Known by |\n|---|---|---|\n| F1 | v | |\n", encoding="utf-8")
            return diz(ok=False, script="book.py")
        t = dict(E2=("5 dia", "", "viu", "Ana", ""), E3=("2 dia", "viu", "", "", "Ana"))
        s = livro(rede, **t)
        self.assertNotIn("volta do dia", s)
        self.assertNotIn("lê 'viu'", s)
        self.assertIn("em alguma ordem, ainda não passou por E2-S1", s)
        s = livro([("E1", ""), ("E3", "E1"), ("E2", "E3")], **t)
        self.assertIn("sem ter descoberto", s)
        self.assertIn("lê 'viu', que nenhuma cena anterior", s)
        self.assertIn("volta do dia 5", livro([("E1", ""), ("E2", "E1"), ("E3", "E2")], **t))

    def test_dividir_e_decisoes(self):
        """Dividir não perde nem muda texto, e recusa o que daria errado. As decisões saem do STATUS.md."""
        self.script("project.py", "init")
        d = self.jogo / "docs"
        (d / "design").mkdir(exist_ok=True)
        partes = "".join(f"### {i}. {n}: Grupo\n\nTexto {n} ação. {'palavra ' * 200}\n\n#### Dentro\n- x\n\n```\n#### comentário\n```\n\n" for i, n in enumerate("AA BB CC DD EE FF GG HH II JJ KK".split()))
        (d / "design/groups.md").write_text(f"# Grupos\nIntro.\n\n## Lista\n\n{partes}## Fim\nÚltimo.\n", encoding="utf-8")
        self.assertIn("11 partes", self.script("project.py", "status"))
        corta = lambda *a, ok=True: self.script("docs.py", "split", "design/groups.md", "--level", "3", *a, ok=ok)
        corta("--to", "design/g/igual.md", ok=False)
        corta("--to", "../fora/{name}.md", ok=False)
        self.assertFalse((self.jogo / "fora").exists())
        (d / "design/outro.md").write_text("# O\nVer `groups.md`, \"BB\".\n", encoding="utf-8")
        self.assertIn("design/outro.md:2", corta("--name", r"\b([A-Z]{2}):", "--to", "design/g/{name}.md"))
        bb = (d / "design/g/BB.md").read_text(encoding="utf-8")
        self.assertTrue(bb.startswith("# 1. BB: Grupo\n\nTexto BB ação."), bb[:60])
        self.assertIn("\n## Dentro\n- x\n", bb)
        self.assertIn("```\n#### comentário\n```", bb)
        resto = (d / "design/groups.md").read_text(encoding="utf-8")
        self.assertIn("## Fim\nÚltimo.", resto)
        self.assertNotIn("Texto", resto)
        s = d / "STATUS.md"
        s.write_text(s.read_text(encoding="utf-8").replace("As decisões travadas estão em `decisions.md`.", "## Decisões travadas\n| Data | Decisão | Motivo |\n|---|---|---|\n" + "| 2026-01-02 | Sem mapa | Pedido |\n" * 6), encoding="utf-8")
        (d / "decisions.md").unlink()
        self.assertIn("docs.py tidy", self.script("project.py", "status"))
        self.script("docs.py", "tidy")
        self.assertNotIn("Sem mapa", s.read_text(encoding="utf-8"))
        self.assertEqual((d / "decisions.md").read_text(encoding="utf-8").count("Sem mapa"), 6)
        self.assertIn("Dúvidas", s.read_text(encoding="utf-8"))
        s.write_text(s.read_text(encoding="utf-8").replace("As decisões travadas estão em `decisions.md`.", "## Decisões travadas\n| Data | Decisão | Motivo |\n|---|---|---|\n| 2026-01-02 | Sem mapa | Pedido |\n| 2026-01-03 | Anotada depois | x |\n"), encoding="utf-8")
        self.script("docs.py", "tidy")  # com decisions.md já lá, junta sem repetir
        juntas = (d / "decisions.md").read_text(encoding="utf-8")
        self.assertEqual((juntas.count("Sem mapa"), juntas.count("Anotada depois")), (6, 1))
        self.assertNotIn("Anotada", s.read_text(encoding="utf-8"))

    def test_plano(self):
        self.script("project.py", "init")
        self.script("plan.py", "new", "T001", "Mira")
        f = self.jogo / "docs/versions/v0.1.0/plans/T001.md"
        self.script("plan.py", "check", f, ok=False)  # o modelo em branco não passa
        self.assertIn("## Critério de aceite", f.read_text(encoding="utf-8"))
        pac = "### {0} X\n- files: `{1}`\n- depends on: {2}\n- editor: {3}\n- skills: code-quality-csharp\n- used:\n- acceptance: {4}\n\n**{What}:** a\n\n**{How}:** b\n\n**{How to test}:** c\n\n**{Done when}**\n- [ ] d\n\n"
        import texts
        ingles = {v: v for v in texts.TITULOS.values()}
        portugues = {v: k for k, v in texts.TITULOS.items()}

        def monta(pacotes, teste="| A1 | jogando | x | y |", n=1, em=ingles):
            f.write_text("---\nid: T001\n---\n" + "".join(f"## {em[s]}\n{x}\n" for s, x in (("What will be developed", "x"), ("Current state", "x"), ("How it will be", "x"),
                         ("Packages", "".join(pac.format(*p, **em) for p in pacotes)), ("How it will be tested", teste), ("Acceptance criteria", "\n".join(f"- [ ] A{k}: ok" for k in range(1, n + 1))),
                         ("Risks", ""), ("Out of the plan", ""), ("Questions", "none"))), encoding="utf-8")
            r = subprocess.run([sys.executable, str(AQUI / "skills/game-maestro/scripts/plan.py"), "check", str(f)], capture_output=True, text=True, encoding="utf-8")
            return r.returncode, r.stdout + r.stderr
        for em in (ingles, portugues):
            cod, saida = monta([("P1", "a.cs", "none", "no", "A1"), ("P2", "b.cs", "none", "no", ""), ("P3", "A.cs", "P2", "no", "")], em=em)
            self.assertEqual(cod, 0, saida)
            self.assertRegex(saida, r"(?s)Onda 1: 2.*P1.*P2.*Onda 2: 1.*P3")
        self.assertRegex(monta([("P1", "a.unity", "none", "yes", "A1"), ("P2", "b.unity", "none", "yes", "")])[1], r"(?s)Onda 1: 1.*Onda 2: 1")
        self.assertIn("círculo", monta([("P1", "a", "P2", "no", "A1"), ("P2", "b", "P1", "no", "")])[1])
        self.assertIn("A1 não aparece", monta([("P1", "a", "none", "no", "A1")], teste="nada")[1])
        self.assertIn("nenhum pacote entrega", monta([("P1", "a", "none", "no", "")])[1])
        # Skill é obrigatória: existe, ou há motivo, e o pacote só fica pronto se ela foi usada
        def com(de, para):
            monta([("P1", "a.cs", "none", "no", "A1")])
            f.write_text(f.read_text(encoding="utf-8").replace(de, para), encoding="utf-8")
            r = subprocess.run([sys.executable, str(AQUI / "skills/game-maestro/scripts/plan.py"), "check", str(f)], capture_output=True, text=True, encoding="utf-8")
            return r.returncode, r.stdout + r.stderr
        s = "- skills: code-quality-csharp"
        for ruim, diz in (("- skills: none", "none: motivo"), ("- skills:", "none: motivo"), ("- skills: code-inventada", "não está instalada"), (s + ", code-tests-unity, gd-economy", "o máximo é 2")):
            cod, saida = com(s, ruim)
            self.assertEqual(cod, 1, saida)
            self.assertIn(diz, saida)
        self.assertEqual(com(s, "- skills: none: só troca um número, sem código")[0], 0)
        pronto = com("- depends on", "- status: done\n- depends on")
        self.assertIn("'used' não tem code-quality-csharp", pronto[1])
        self.assertEqual(com("- used:", "- status: done\n- used: code-quality-csharp")[0], 0)
        self.assertEqual(com("- used:\n", "- status: done\n")[0], 0)  # plano da 1.2 já pronto só avisa
        # Uma funcionalidade por tarefa: plano grande não passa, mas dois pequenos andam juntos
        self.assertIn("máximo é 3", monta([(f"P{k}", f"{k}.cs", "none", "no", "A1") for k in range(1, 5)])[1])
        dez = " ".join(f"A{k}" for k in range(1, 11))
        cod, saida = monta([("P1", "a.cs", "none", "no", dez)], teste=dez, n=10)
        self.assertEqual(cod, 0, saida)
        self.assertIn("11 critérios de aceite", monta([("P1", "a.cs", "none", "no", dez)], n=11)[1])
        monta([("P1", "a.cs", "none", "no", "A1"), ("P2", "b.cs", "none", "no", "")])
        g = f.with_name("T002.md")
        g.write_text(f.read_text(encoding="utf-8").replace("T001", "T002").replace("b.cs", "c.cs"), encoding="utf-8")
        self.assertRegex(self.script("plan.py", "check", f, g), r"(?s)Onda 1: 3.*T001-P1.*T001-P2.*T002-P2.*Onda 2: 1.*T002-P1.*de T001-P1")

    def test_versoes(self):
        """Só a versão atual é lida. O aberto passa para a próxima, o feito fica com um resumo, e a busca acha."""
        self.script("project.py", "init", "--track", "full")
        self.assertIn("mais de uma funcionalidade", self.script("project.py", "new", "task", "Comprar e vender torre"))
        self.assertNotIn("Aviso", self.script("project.py", "new", "task", "Drone segue a rota"))
        self.script("plan.py", "new", "T001", "x")
        self.script("plan.py", "new", "T002", "x")
        v1 = self.jogo / "docs/versions/v0.1.0"
        feita = next(v1.glob("tasks/T002*"))
        feita.write_text(feita.read_text(encoding="utf-8").replace("status: backlog", "status: done"), encoding="utf-8")
        self.script("project.py", "version", "v0.2.0")
        self.assertEqual(self.achar("versions/**/*.md"), ["versions/v0.1.0/plans/T002.md", "versions/v0.1.0/summary.md", "versions/v0.1.0/tasks/T002-drone-segue-a-rota.md", "versions/v0.2.0/plans/T001.md", "versions/v0.2.0/tasks/T001-comprar-e-vender-torre.md"])
        self.assertIn("T002 Drone segue a rota", (v1 / "summary.md").read_text(encoding="utf-8"))
        self.assertIn("Tarefas: backlog 1\n", self.script("project.py", "status"))
        self.assertIn("v0.1.0/tasks/T002", self.script("project.py", "search", "ROTA"))
        self.assertIn("T003", self.script("project.py", "new", "task", "Outra"))  # o número não recomeça
        self.script("project.py", "version", "v0.1.0", ok=False)
        self.script("project.py", "version", "v1.0.0", "--rename")
        self.assertIn("versão: v1.0.0", self.script("project.py", "status"))

    def test_rodadas(self):
        """Da rodada que falha à que passa: prova obrigatória, defeito com ficha e repetição do que falhou."""
        self.script("project.py", "init")
        self.script("project.py", "new", "task", "Mira")
        r = lambda *a, **k: self.script("rounds.py", *a, **k)
        planos = self.jogo / "docs/versions/v0.1.0/plans"
        planos.mkdir()
        (planos / "T001.md").write_text("---\nid: T001\n---\n## Como será testado\n| C | T | Como | R |\n|---|---|---|---|\n| A1 | automático | nunit | ok |\n| A2 | jogando | vender | metade |\n\n## Riscos\n", encoding="utf-8")
        self.assertIn("R01: 5 caso(s)", r("new", "Torre atira", "--build", "aaa", "--plan", "T001"))
        r("new", "Outra", "--build", "aaa", ok=False)  # uma por vez
        f = next(self.jogo.glob("docs/versions/v0.1.0/rounds/R01*"))
        self.assertIn("## Casos", f.read_text(encoding="utf-8"))
        self.assertIn("T001-A2", f.read_text(encoding="utf-8"))
        r("add", "R01", "--who", "human", "--from", "explore", "--steps", "ouvir a|b", "--expected", "claro")
        self.assertIn("Continuar a rodada R01", self.script("project.py", "status"))
        for vazia in ("", "ok", "Passou."):
            r("result", "R01", "K1", "pass", "--evidence", vazia, ok=False)
        for k in (1, 2, 3, 4, 6):
            r("result", "R01", f"K{k}", "pass", "--evidence", f"vida {k}")
        r("result", "R01", "K5", "fail", "--evidence", "voltou 100", "--fix", "C009", ok=False)
        r("result", "R01", "K5", "fail", "--evidence", "voltou 100")
        self.assertIn("Criar a ficha de K5", self.script("project.py", "status"))
        self.script("project.py", "new", "fix", "Venda errada", "--severity", "high")
        r("result", "R01", "K5", "fail", "--fix", "C001")
        self.assertIn("voltou 100", f.read_text(encoding="utf-8"))
        r("close", "R01", ok=False)
        r("next", "R01", "--build", "bbb", ok=False)  # defeito grave ainda aberto
        self.assertIn("Consertar C001", self.script("project.py", "status"))
        c = next(self.jogo.glob("docs/versions/v0.1.0/fixes/C001*"))
        c.write_text(c.read_text(encoding="utf-8").replace("status: backlog", "status: review"), encoding="utf-8")
        self.assertIn("R02: repete K5", r("next", "R01", "--build", "bbb"))
        self.assertIn("result: failed", f.read_text(encoding="utf-8"))
        r("result", "R01", "K5", "pass", "--evidence", "mudei", ok=False)  # fechada não muda
        g = next(self.jogo.glob("docs/versions/v0.1.0/rounds/R02*"))
        self.assertEqual(g.read_text(encoding="utf-8").count("| K"), 5)
        r("result", "R02", "K1", "blocked", "--evidence", "editor fechado")
        for k in (2, 3, 4):
            r("result", "R02", f"K{k}", "pass", "--evidence", f"vida {k}")
        self.assertIn("fechar a ficha", r("result", "R02", "K5", "pass", "--evidence", "voltou 50"))
        r("close", "R02", ok=False)  # bloqueado não é passou
        r("next", "R02", "--build", "bbb")
        h = next(self.jogo.glob("docs/versions/v0.1.0/rounds/R03*")).read_text(encoding="utf-8")
        self.assertEqual((h.count("| K"), h.count("smoke-full")), (3, 0))  # sem conserto grave, não joga até o fim de novo
        r("result", "R03", "K1", "blocked", "--evidence", "editor fechado")
        for k in (2, 3):
            r("result", "R03", f"K{k}", "pass", "--evidence", f"vida {k}")
        r("next", "R03", "--build", "bbb", ok=False)  # três seguidas: pergunta antes
        self.assertIn("Já foram 3 rodadas", self.script("project.py", "status"))
        r("result", "R03", "K1", "pass", "--evidence", "menu abriu em 2 s")
        r("close", "R03")
        self.assertIn("R01 failed, R02 failed, R03 passed", self.script("project.py", "status"))
        # Um bloqueio para a rodada, e o que não foi testado passa para a seguinte
        r("new", "Loja", "--build", "ccc")
        r("add", "R04", "--steps", "comprar", "--expected", "sai o dinheiro")
        self.script("project.py", "new", "fix", "Não abre", "--severity", "blocker")
        r("result", "R04", "K1", "fail", "--evidence", "tela preta", "--fix", "C002")
        self.assertIn("Consertar", self.script("project.py", "status"))
        c = next(self.jogo.glob("docs/versions/v0.1.0/fixes/C002*"))
        c.write_text(c.read_text(encoding="utf-8").replace("status: backlog", "status: review"), encoding="utf-8")
        self.assertIn("K5", r("next", "R04", "--build", "ddd"))
        # Aberta, a rodada passa para a versão nova; fechada, fica
        self.script("project.py", "version", "v0.2.0")
        self.assertEqual([x[:-3][-10:] for x in self.achar("versions/v0.2.0/rounds/*.md")], [x[:-3][-10:] for x in self.achar("versions/*/rounds/R05*.md")])

    def test_plano_de_testes(self):
        """Todo teste tem dono, momento e lugar, e os ao vivo entram na rodada certa."""
        self.script("project.py", "init")
        self.script("rounds.py", "check-plan", ok=False)
        self.script("rounds.py", "plan")
        self.script("rounds.py", "check-plan", ok=False)  # vazio não passa
        f = self.jogo / "docs/versions/v0.1.0/test-plan.md"
        base = f.read_text(encoding="utf-8")
        self.assertIn("# Plano de testes da v0.1.0", base)
        traco = "|---" * 12 + "|\n"
        poe = lambda linhas: f.write_text(base.replace(traco, traco + linhas), encoding="utf-8")
        self.script("rounds.py", "check-plan", ok=False)
        exemplo = (AQUI / "skills/game-test-rounds/references/planning.md").read_text(encoding="utf-8").split("```markdown")[1].split("```")[0]
        linhas = "\n".join(x for x in exemplo.splitlines() if x.startswith("| V")) + "\n"
        poe(linhas)
        self.assertIn("a tarefa T004 não existe", self.script("rounds.py", "check-plan", ok=False))
        for n in "Mira", "Tiro", "Base":
            self.script("project.py", "new", "task", n)
        linhas = linhas.replace("T004", "T001")
        poe(linhas)
        self.assertRegex(self.script("rounds.py", "check-plan"), r"(?s)4 teste.*programmer\s+1: V1.*players\s+1: V4")
        poe(linhas.replace("| live | ai |", "| live | |"))
        self.assertIn("V2: um teste live é feito por ai ou human", self.script("rounds.py", "check-plan", ok=False))
        poe(linhas)
        self.assertIn("5 caso(s)", self.script("rounds.py", "new", "Tudo", "--kind", "regression", "--build", "aaa", "--test-plan"))
        self.script("project.py", "version", "v0.2.0")
        self.assertIn("4 teste(s) vieram da v0.1.0", self.script("rounds.py", "plan"))
        self.script("rounds.py", "check-plan")

    def test_nao_repetir_a_toa(self):
        """Pula o que não mudou, roda o rápido, adia o demorado e respeita o risco alto e a publicação."""
        self.script("project.py", "init")
        g = lambda *c: subprocess.run(["git", "-c", "user.name=a", "-c", "user.email=a@a", *c], cwd=self.jogo, check=True, capture_output=True)
        g("init", "-q")
        muda = lambda c, x: ((self.jogo / c).parent.mkdir(parents=True, exist_ok=True), (self.jogo / c).write_text(x))
        muda("Assets/Economia/a.cs", "1")
        muda("Assets/Torre/b.cs", "1")
        plano = self.jogo / "docs/versions/v0.1.0/test-plan.md"
        plano.write_text("| V1 | Venda | high | live | ai | feature, release | x | y | z | slow | Assets/Economia | |\n| V2 | Onda | low | live | ai | feature, regression | x | y | z | slow | | |\n"
                         "| V3 | Carga | low | automatic | programmer | commit | x | y | z | slow | | |\n", encoding="utf-8")

        def vence(momento):
            etapa, r = "", {}
            for x in self.script("testruns.py", "due", "--moment", momento).splitlines():
                if x and not x.startswith(" "):
                    etapa = x.split()[0]
                elif x:
                    r[x.split()[0]] = etapa
            return r
        self.assertEqual(vence("wave"), {"auto-fast": "Rodar"})
        self.assertEqual(vence("task"), dict.fromkeys(("auto-fast", "auto-slow", "V1", "V2"), "Rodar"))
        for i in "auto-fast", "auto-slow", "V1", "V2":
            self.script("testruns.py", "record", i, "pass", "--seconds", "90")
        self.script("testruns.py", "record", "V9", "pass", ok=False)
        self.assertEqual(set(vence("task").values()), {"Pular"})
        g("add", "-A")
        g("commit", "-qm", "x")  # gravar o mesmo conteúdo não é mudança
        muda("docs/nota.md", "x")
        self.assertEqual(set(vence("milestone").values()), {"Pular"})
        muda("Assets/Torre/b.cs", "2")
        self.assertEqual(vence("task"), {"auto-fast": "Rodar", "auto-slow": "Deixar", "V1": "Pular", "V2": "Deixar"})
        self.assertEqual(vence("milestone"), {"auto-fast": "Rodar", "auto-slow": "Rodar", "V1": "Pular", "V2": "Rodar"})
        self.assertEqual(vence("release")["V1"], "Rodar")  # passar no editor não vale pelo jogo gerado
        muda("Assets/Economia/novo.cs", "1")
        self.assertEqual(vence("task")["V1"], "Rodar")  # risco alto não espera
        # A rodada deixa de fora o que não precisa, e o resultado dela fica anotado
        self.assertIn("Fora desta rodada: V2", self.script("rounds.py", "new", "A", "--build", "aaa", "--test-plan"))
        self.script("rounds.py", "result", "R01", "K5", "pass", "--evidence", "voltou 50", "--seconds", "80")
        self.assertEqual(vence("task")["V1"], "Pular")
        # O prazo do demorado venceu
        f = self.jogo / ".skills-jogo/evidence/tests.json"
        f.write_text(re.sub(r'"at": "\d{4}', '"at": "2020', f.read_text()))
        self.assertEqual(vence("task")["V2"], "Rodar")
        # Ao vivo e marcado como rápido não existe
        plano.write_text(plano.read_text(encoding="utf-8").replace("z | slow | Assets/Economia", "z | fast | Assets/Economia"), encoding="utf-8")
        self.assertIn("V1: roda o jogo", self.script("rounds.py", "check-plan", ok=False))
        self.script("testruns.py", "record", "auto-slow", "fail")
        self.assertEqual(vence("task")["auto-slow"], "Rodar")
        self.assertEqual(subprocess.run(["git", "diff", "--cached", "--name-only"], cwd=self.jogo, capture_output=True, text=True).stdout, "")  # o índice da pessoa não muda

    def test_historia(self):
        """O exemplo da skill passa, e cada furo que ela promete achar é achado."""
        roda = lambda *a, ok=True: self.solto("gd-story/scripts/story.py", *a, ok=ok)
        exemplo = re.search(r"```markdown\n(# Story.*?)```", (AQUI / "skills/gd-story/SKILL.md").read_text(encoding="utf-8"), re.S)[1]
        f = self.jogo / "docs/design/story/story.md"
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(exemplo, encoding="utf-8")
        self.assertIn("4 cena(s), 2 personagem(ns), 1 promessa(s)", roda("check", "--root", self.jogo))
        for velho, novo, achado in (("| Liar | Honest |", "| Liar | liar |", "S4: nada muda"), ("| Watched | but |", "| Watched | then |", "link 'then'"),
                                    ("S1, S2, S3 | S4", "S1, S2 | S4", "2 pista(s)"), ("S1, S2, S3 | S4", "S1, S2, S3 | ", "nunca paga"), ("S1, S2, S3 | S4", "S4 | S1", "paga antes"),
                                    ("| 3 | King Brás |", "| 3 | Rei |", "Rei não está"), ("S1, S2, S3 | S4", "S1, S2, S9 | S4", "não existe a cena S9")):
            self.assertIn(velho, exemplo)
            f.write_text(exemplo.replace(velho, novo, 1), encoding="utf-8")
            self.assertIn(achado, roda("check", "--root", self.jogo, ok=False))
        f.write_text(exemplo.replace("Tomé", "Elias"), encoding="utf-8")
        self.assertIn("quase toda história de IA usa: Elias", roda("check", "--root", self.jogo))

    def test_livro_da_historia(self):
        """Os exemplos das skills formam uma história que combina, e cada contradição entre os arquivos é achada."""
        roda = lambda *a, ok=True: self.solto("gd-story/scripts/book.py", *a, "--root", self.jogo, ok=ok)
        d = self.jogo / "docs/design/story"
        (d / "scenes").mkdir(parents=True)
        ler = lambda f, padrao: re.findall(padrao, (AQUI / "skills" / f).read_text(encoding="utf-8"), re.S)
        historia = ler("gd-story/SKILL.md", r"```markdown\n(# Story.*?)```")[0]
        s1, s4 = ler("gd-scene-script/references/examples.md", r"```markdown\n(# S.*?)```")
        (d / "story.md").write_text(historia, encoding="utf-8")
        (d / "bible.md").write_text("| Place | What for |\n|---|---|\n| Great hall | x |\n\n| Fact | Truth | Known by |\n|---|---|---|\n| F1 | He knew | King Brás |\n| F2 | He is bad | |\n", encoding="utf-8")
        fala = lambda i, quem: f"{i},{i[:2]},{quem},One two three,to someone,,draft\n"
        (d / "lines.csv").write_text("id,scene,speaker,text,context,max,status\n" + fala("S1_KING_010", "King Brás") + fala("S1_KING_020", "King Brás") + fala("S1_TOME_030", "Tomé") + fala("S4_KING_010", "King Brás") + fala("S4_TOME_020", "Tomé"), encoding="utf-8")
        (d / "scenes/S1.md").write_text(s1, encoding="utf-8")
        (d / "scenes/S4.md").write_text(s4, encoding="utf-8")
        self.assertIn("S4: é especial e não tem storyboards/S4.md", roda("check", ok=False))
        self.assertIn("S4.md", roda("new", "storyboard", "S4"))
        roda("new", "storyboard", "S4", ok=False)  # não passa por cima
        roda("new", "scene", "S99", ok=False)
        q = d / "storyboards/S4.md"
        certo = ("# S4\n\n- fps: 24\n- speech: 2.5\n\n| Cut | Size | Angle | Camera | Draw | Action | Lines | Sound | Time | Out |\n|---|---|---|---|---|---|---|---|---|---|\n"
                 "| 1 | wide | eye | fix | line 0 70 100 70; box Table 40 60 20 15; person King Brás 35 90 40 right sit sad | He sets <the> pieces | S4_KING_010 | wood | 14 | cut |\n"
                 "| 2 | close | eye | in | person Tomé 50 420 420 front scared; arrow 10 10 30 10; shade 0 0 20 100; oval Moon 70 5 10 10 | He sees it | S4_TOME_020 | | 16+12 | gameplay |\n")
        q.write_text(certo, encoding="utf-8")
        self.assertIn("Tudo combina: 2 de 4 cena(s) com roteiro, 1 storyboard(s)", roda("check"))
        self.assertIn("2 de 4 cenas com roteiro", roda("overview"))
        for velho, novo, achado in (("| 14 | cut", "| 1 | cut", "dura 1.0 s, e as falas pedem 1.7 s"), ("| 2 | close", "| 3 | close", "devia ser o 2"), ("16+12", "16+30", "menos de 24 quadros"), ("eye | in", "eye | zoom", "camera é"),
                                    ("sit sad", "sit bored", "não conheço bored"), ("box Table 40 60 20 15", "box Table 40", "box pede nome e 4 números"), ("S4_TOME_020", "", "falas fora do storyboard: S4_TOME_020")):
            self.assertIn(velho, certo)
            q.write_text(certo.replace(velho, novo, 1), encoding="utf-8")
            self.assertIn(achado, roda("check", ok=False))
        q.write_text(certo, encoding="utf-8")
        for f, texto, velho, novo, achado in (("S4", s4, "Tomé, Player", "Player", None), ("S4", s4, "when: 6 night", "when: 0 night", "volta do dia 1 para o 0"), ("S4", s4, "reads: first_loss", "reads: other", "lê 'other'"),
                                              ("S4", s4, "Great hall", "Kitchen", "o lugar 'Kitchen' não está"), ("S1", s1, "| F2 | Tomé, Player | |", "| F1 | | Tomé |", "Tomé age sabendo F1 (He knew) sem ter descoberto"),
                                              ("S1", s1, "| waits |", "| sleeps |", "falta dizer o que acontece se o jogador: waits"), ("S1", s1, "tension: 2", "tension: 9", "tension vai de 1 a 5"), ("S1", s1, "who: Tomé, King Brás", "who: Tomé", "King Brás fala")):
            self.assertIn(velho, texto)
            (d / f"scenes/{f}.md").write_text(texto.replace(velho, novo, 1), encoding="utf-8")
            r = roda("check", ok=achado is None)
            if achado:
                self.assertIn(achado, r)
            (d / f"scenes/{f}.md").write_text(texto, encoding="utf-8")
        roda("build")
        t = (d / "storybook.html").read_text(encoding="utf-8")
        self.assertIn("He sets &lt;the&gt; pieces", t)
        self.assertEqual(t.count('class="qd"'), 2)
        self.assertNotRegex(t, r"https?://")  # abre sem internet
        for svg in re.findall(r"<svg.*?</svg>", t, re.S):
            ElementTree.fromstring(svg)

    def test_indice(self):
        """O índice aponta a linha certa, deixa de fora o que não vale, e o projeto antigo continua funcionando."""
        roda = lambda *a, ok=True: self.script("docs.py", *a, ok=ok)
        roda("index", ok=False)
        self.script("project.py", "init", "--engine", "Unity 6000.3")
        d = self.jogo / "docs"
        grande = "# Mundo\n\nO reino da sopa ruim e do rei triste.\n\n## Rei\n" + "Ele come de olhos fechados. " * 60 + "\n\n```\n## falso\n```\n\n## Corte\nDedos queimados à noite.\n"
        (d / "design").mkdir(exist_ok=True)
        (d / "design/bible.md").write_text(grande, encoding="utf-8")
        (d / "design/story.md").write_text(re.search(r"```markdown\n(# Story.*?)```", (AQUI / "skills/gd-story/SKILL.md").read_text(encoding="utf-8"), re.S)[1], encoding="utf-8")
        (d / "versions/v0.0.1").mkdir()
        (d / "versions/v0.0.1/summary.md").write_text("# Segredo antigo\n", encoding="utf-8")
        self.assertIn("4 cena(s)", self.solto("gd-story/scripts/story.py", "check", "--root", self.jogo))  # ainda no lugar antigo
        self.assertIn("design/story.md -> design/story/story.md", roda("tidy"))
        self.assertIn("4 cena(s)", self.solto("gd-story/scripts/story.py", "check", "--root", self.jogo))
        self.assertIn("Já está arrumado", roda("tidy"))
        t = (d / "INDEX.md").read_text(encoding="utf-8")
        self.assertRegex(t, r"(?m)^bible\.md \d+ Mundo: O reino da sopa ruim")
        linha = int(re.search(r"(\d+) Corte", t)[1])
        self.assertEqual((d / "design/story/bible.md").read_text(encoding="utf-8").splitlines()[linha - 1], "## Corte")
        self.assertNotIn("falso", t)
        self.assertNotIn("Segredo", t)
        self.assertIn("v0.0.1", t)
        self.assertIn("já estava em dia", roda("index"))
        self.assertEqual(roda("read", "docs/design/story/bible.md", "corte").strip(), "## Corte\nDedos queimados à noite.")
        self.assertIn("design/story/bible.md", roda("read", "bible.md", ok=False))
        (d / "design/story/lines.csv").write_text('id,scene,text\na,S1,"Oi, rei"\nb,S2,Tchau\n', encoding="utf-8")
        self.assertEqual(roda("read", "design/story/lines.csv", "s1").strip(), 'id,scene,text\na,S1,"Oi, rei"')
        roda("read", "../CLAUDE.md", ok=False)
        gangues = "".join(f"### Gangue {n}\n" + "Carros e motivo. " * 40 + "\n" for n in range(9))
        (d / "design/story/gangs.md").write_text("# Gangues\n\n## Todas\n" + gangues + "## Risco\nPouco.\n", encoding="utf-8")
        roda("index")
        t = (d / "INDEX.md").read_text(encoding="utf-8")
        self.assertRegex(t, r"3 Todas \{4 Gangue 0; .*Gangue 8\}; \d+ Risco")  # seção grande mostra o que tem dentro
        self.assertNotIn("**", t)
        self.assertRegex(roda("find", "dedos queimados noite"), r"^design/story/bible\.md:\d+ \[Corte\]")
        (d / "design/loop.md").write_text("# Laço\n", encoding="utf-8")
        self.assertIn("docs/INDEX.md", self.script("project.py", "status"))
        self.assertIn("\nloop.md ", (d / "INDEX.md").read_text(encoding="utf-8"))

    def test_ordem(self):
        """O próximo passo segue a ordem: documentos da fase, história passo a passo e tarefas depois das que elas esperam."""
        d = self.jogo / "docs"
        self.script("project.py", "init", "--track", "full", "--engine", "Unity 6000.3")
        st = d / "STATUS.md"
        fase = lambda f: st.write_text(re.sub(r"phase: \w+", f"phase: {f}", st.read_text(encoding="utf-8"), count=1), encoding="utf-8")
        passo = lambda: self.script("project.py", "status").split("Próximo passo: ")[1].splitlines()[0]
        def cria(nome, texto="# x\n"):
            (d / nome).parent.mkdir(parents=True, exist_ok=True)
            (d / nome).write_text(texto, encoding="utf-8")
        fase("plan")
        for doc in ("design/idea.md", "design/idea-validation.md", "design/concept.md", "design/loop.md", "design/scope.md", "technical/architecture.md"):
            self.assertIn(doc, passo())
            cria(doc)
        self.assertNotIn("docs/", passo())
        cria("design/story/story.md", "# H\n\n## Sinopse\n")
        self.assertIn("passo 5 de 10", passo())
        cria("design/story/story.md", "# H\n\n| Scene | Level |\n|---|---|\n| S1 | 1 |\n| S2 | 2 |\n")
        for arquivo, texto, antes in (("validation.md", "x", "gd-validate-story"), ("bible.md", "x", "gd-story-bible"), ("scenes/S1.md", "x", "roteiro de S1, S2 (gd-scene-script)"), ("scenes/S2.md", "x", "roteiro de S2 (gd-scene-script)"),
                                      ("lines.csv", "id,scene,text\na,S1,oi\nb,S2,oi\n", "falas de S1, S2"), ("storyboards/S2.md", "x", "gd-storyboard")):
            self.assertIn(antes, passo())
            cria(f"design/story/{arquivo}", texto)
        self.assertNotIn("História", passo())
        fase("build")
        for n in ("Um", "Dois"):
            self.script("project.py", "new", "task", n)
        t1, t2 = sorted((d / "versions/v0.1.0/tasks").glob("*.md"))
        muda = lambda f, a, b: f.write_text(f.read_text(encoding="utf-8").replace(a, b, 1), encoding="utf-8")
        muda(t1, "depends: none", "depends: T002")
        for f in (t1, t2):
            muda(f, "status: backlog", "status: ready")
        self.assertIn("T002", passo())
        self.assertIn("T001 espera T002", self.script("project.py", "status"))
        muda(t2, "status: ready", "status: done")
        self.assertIn("T001", passo())

    def test_nomes(self):
        roda = lambda *a, ok=True: self.solto("gd-naming/scripts/names.py", *a, ok=ok)
        r = roda("title", "Sopa", "Elias 2: o farol", "Cassa", "Caça")
        for x in ("uma palavra curta", "número", "dois pontos", "batido", "tem acento", "Soam igual: Cassa e Caça"):
            self.assertIn(x, r)
        d = self.jogo / "docs/design/story"
        d.mkdir(parents=True)
        (d / "story.md").write_text("| Character | Wants |\n|---|---|\n| Rei Baltasar | a |\n| Dona Belmira | b |\n| Marina | c |\n| Mariana | d |\n", encoding="utf-8")
        r = roda("cast", "--root", self.jogo)
        self.assertIn("Rei Baltasar e Dona Belmira começam pela mesma letra", r)
        self.assertIn("Marina e Mariana se parecem demais", r)
        self.assertNotIn("Rei Baltasar e Marina", r)
        f = d / "naming.md"
        f.write_text("# N\n\n## Curta\nPerca de propósito para um rei mimado sem que ele perceba, em provas curtas de tabuleiro. Um jogo de fingir, com um banquete horrível que todo mundo elogia.\n\n## Outra\nMergulhe em https://x.com\n", encoding="utf-8")
        self.assertIn("Cabe", roda("text", f, "--kind", "steam-short", "--section", "Curta"))
        r = roda("text", f, "--kind", "steam-short", "--section", "Outra", ok=False)
        self.assertIn("tem link", r)
        self.assertIn("mergulhe em", r)

    def test_falas(self):
        """O id não muda, o texto cabe na legenda e o que sai para cada engine abre de volta igual."""
        roda = lambda *a, ok=True: self.solto("gd-dialogue/scripts/lines.py", *a, "--root", self.jogo, ok=ok)
        f = self.jogo / "docs/design/story/lines.csv"
        f.parent.mkdir(parents=True, exist_ok=True)
        topo, um, dois = "id,scene,speaker,text,context,max,status\n", 'S1_REI_010,S1,Rei,"Diga ""xeque"", {nome}.",Para Tomé,,recorded\n', "S1_TOME_020,S1,Tomé,Perdi.,Ao rei,,draft\n"
        f.write_text(topo + um + dois, encoding="utf-8")
        self.assertIn("2 fala(s)", roda("check"))
        self.assertRegex(roda("stats"), r"Rei +1 fala")
        git = lambda *a: subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", *a], cwd=self.jogo, check=True, capture_output=True)
        git("init", "-q")
        git("add", "docs")
        git("commit", "-qm", "x")
        f.write_text(topo + um.replace("xeque", "mate") + dois, encoding="utf-8")
        self.assertIn("S1_REI_010 mudou de texto: revisar a tradução e gravar de novo", roda("check"))
        f.write_text(topo + um + dois.replace("_020", "_030"), encoding="utf-8")
        self.assertIn("S1_TOME_020 virou S1_TOME_030", roda("check", ok=False))
        for ruim, achado in ((dois.replace("Perdi.", "a" * 81), "cabem 80"), (dois + dois, "2 vezes"), (dois.replace("S1_TOME_020", "fala 1"), "não é um id"), (dois.replace("draft", "ok"), "status")):
            f.write_text(topo + ruim, encoding="utf-8")
            self.assertIn(achado, roda("check", ok=False))
        f.write_text(topo + um + dois, encoding="utf-8")
        roda("export", "unity", "--output", "u.csv", ok=False)  # sem o idioma a Unity não acha a coluna
        roda("export", "unity", "--lang", "Portuguese (Brazil)(pt-BR)", "--output", "loc/u.csv")
        roda("export", "unreal", "--output", "loc/ue.csv")
        ler = lambda n: list(csv.reader((self.jogo / "loc" / n).read_text(encoding="utf-8-sig").splitlines()))
        self.assertEqual(ler("u.csv")[:2], [["Key", "Shared Comments", "Portuguese (Brazil)(pt-BR)"], ["S1_REI_010", "Rei: Para Tomé", 'Diga "xeque", {nome}.']])
        self.assertEqual(ler("ue.csv")[:2], [["Key", "SourceString", "Comment"], ["S1_REI_010", 'Diga "xeque", {nome}.', "Rei: Para Tomé"]])

    def test_relatorio_dos_testes(self):
        """O tempo medido corrige a marca, e um filtro parcial não aprova o grupo inteiro."""
        self.script("project.py", "init")
        caso = lambda n, s, r="Passed", dentro="": f'<test-case fullname="{n}" result="{r}" duration="{s}">{dentro}</test-case>'
        lento = '<properties><property name="Category" value="Slow" /></properties>'

        def xml(nome, plataforma, *casos):
            f = self.jogo / nome
            f.write_text(f'<?xml version="1.0" encoding="utf-8"?><test-run result="Passed"><test-suite type="Assembly"><properties><property name="platform" value="{plataforma}" /></properties>{"".join(casos)}</test-suite></test-run>', encoding="utf-8")
            return f
        rapido = xml("a.xml", "EditMode", caso("Loja.Vende", 0.01), caso("Mapa.Gera", 3.5), caso("Loja.Velha", 0.01), caso("X.Pulado", 0, "Skipped"))
        r = self.script("testruns.py", "report", rapido)
        self.assertRegex(r, r"(?s)auto-fast: 3 teste.*Marcar como Slow.*3\.5 s  Mapa\.Gera")
        # Tela é sempre demorada, por mais rápida que seja; a marca sem motivo é apontada depois de 3 vezes
        for _ in range(3):
            r = self.script("testruns.py", "report", xml("b.xml", "EditMode", caso("Save.Le", 0.1, dentro=lento)), xml("c.xml", "PlayMode", caso("Menu.Abre", 0.1)))
        self.assertIn("auto-slow: 2 teste", r)
        self.assertRegex(r, r"(?s)Podem perder a marca.*Save\.Le")
        self.assertNotIn("Menu.Abre", r)
        self.assertRegex(self.script("testruns.py", "heavy"), r"3\.5 s  auto-fast +Mapa\.Gera")
        parcial = xml("a.xml", "EditMode", caso("Loja.Vende", 0.01), caso("Mapa.Gera", 3.5))
        self.assertIn("Não anotei como aprovado", self.script("testruns.py", "report", parcial))
        self.assertNotIn("Não anotei", self.script("testruns.py", "report", parcial, "--forget"))
        self.assertIn("falhou: Loja.Vende", self.script("testruns.py", "report", xml("a.xml", "EditMode", caso("Loja.Vende", 1, "Failed"))))
        self.script("testruns.py", "report", xml("a.xml", "EditMode"), ok=False)  # zero testes não é sucesso
        j = self.jogo / "index.json"
        j.write_text('{"succeeded": 2, "tests": [{"fullTestPath": "Project.Functional Tests.Fase.Onda", "state": "Success", "duration": 9}, {"fullTestPath": "MyGame.Fast.Venda", "state": "Success", "duration": 0.1}]}', encoding="utf-8-sig")
        r = self.script("testruns.py", "report", j)
        self.assertIn("auto-slow: 1 teste(s) em 9.0 s", r)
        self.assertIn("auto-fast: 1 teste", r)

    def test_planejamento_chama_o_teste(self):
        self.script("project.py", "init", "--track", "fast")
        d = self.jogo / "docs"
        e = d / "STATUS.md"
        e.write_text(re.sub(r"^phase: .*", "phase: build", e.read_text(encoding="utf-8"), flags=re.M), encoding="utf-8")
        for x in "design/game.md",:
            (d / x).parent.mkdir(exist_ok=True)
            (d / x).write_text("# Jogo\n\nTexto pronto.\n", encoding="utf-8")
        for n in "Mira", "Tiro":
            self.script("project.py", "new", "task", n)
        self.assertIn("Preparar T001", self.script("project.py", "status"))  # duas tarefas: os critérios bastam
        self.script("project.py", "new", "task", "Base")
        self.assertIn("Fazer o plano de testes", self.script("project.py", "status"))
        (d / "versions/v0.1.0/test-plan.md").write_text("| V1 | Venda | high | live | ai | feature | x | y | z | slow | | T001 |\n", encoding="utf-8")
        self.assertIn("Preparar T001", self.script("project.py", "status"))
        # O teste dado à tarefa precisa estar no plano dela
        exemplo = (AQUI / "skills/game-maestro/references/plan-example.md").read_text(encoding="utf-8")
        p = d / "versions/v0.1.0/plans/T001.md"
        p.parent.mkdir(exist_ok=True)
        p.write_text(re.search(r"````markdown\n(.*?)\n````", exemplo, re.S)[1], encoding="utf-8")
        self.assertIn("pede V1 (Venda)", self.script("plan.py", "check", p, ok=False))
        p.write_text(p.read_text(encoding="utf-8") + "\nV1\n", encoding="utf-8")
        self.script("plan.py", "check", p)

    def test_avisos_curtos(self):
        self.script("project.py", "init")
        for n in range(1, 31):
            (self.jogo / f"docs/versions/v0.1.0/tasks/T{n:03d}-x.md").write_text(f"---\nid: T{n:03d}\nstatus: done\n---\n# T{n:03d} x\n", encoding="utf-8")
        (self.jogo / "docs/improvements.md").write_text("x\n" * 201, encoding="utf-8")
        s = self.script("project.py", "status")
        self.assertIn("30 fichas (T001, T002, T003...): está feita sem evidência", s)
        self.assertIn("improvements.md tem 201 linhas", s)
        self.assertLess(s.count("\n"), 20)

    def test_idioma_dos_documentos(self):
        """O texto segue a configuração. Nomes, chaves e estados são sempre em inglês."""
        for qual, titulo in (("English", "## Done when"), ("Português (Brasil)", "## Pronto quando")):
            self.idioma(qual)
            self.script("project.py", "init")
            self.script("project.py", "new", "task", "Mira")
            f = max((self.jogo / "docs/versions/v0.1.0/tasks").glob("*.md"))
            t = f.read_text(encoding="utf-8")
            self.assertIn(titulo, t)
            self.assertIn("status: backlog", t)

    def test_migrar(self):
        d = self.jogo / "docs"
        for nome, t in {"ESTADO.md": "---\ntrilha: completa\nfase: evolucao\nengine: U\nversao_publicada: v1.0.0\n---\n# Estado do jogo\n\n## Dúvidas abertas\n",
                        "producao/tarefas/T001-a.md": "---\nid: T001\nestado: feita\nentrega: nenhuma\n---\n# T001 A\n\n## Evidência\nvi no jogo\n", "producao/tarefas/T002-b.md": "---\nid: T002\nestado: fila\nentrega: nenhuma\n---\n# T002 B\n",
                        "producao/planos/T001.md": "---\nid: T001\n---\n### P1 X\n- estado: feito\n- depende de: nenhum\n", "lancamentos/v1.0.0.md": "---\nestado: publicada\n---\n", "tecnico/meu.md": "x",
                        "design/jogo.md": "ver docs/producao/tarefas/T001-a.md e docs/design/conceito.md", "design/conceito.md": "a tarefa fica pronta na fila\n"}.items():
            (d / nome).parent.mkdir(parents=True, exist_ok=True)
            (d / nome).write_text(t, encoding="utf-8")
        self.assertIn("migrate", self.script("project.py", "status"))
        self.script("project.py", "migrate")
        self.assertEqual(self.achar("**/*"), ["STATUS.md", "design/concept.md", "design/game.md", "technical/meu.md", "versions/v1.0.0/plans/T001.md", "versions/v1.0.0/release.md", "versions/v1.0.0/tasks/T001-a.md", "versions/v1.1.0/tasks/T002-b.md"])
        self.assertEqual((d / "design/game.md").read_text(encoding="utf-8"), "ver docs/versions/v1.0.0/tasks/T001-a.md e docs/design/concept.md")
        self.assertEqual((d / "design/concept.md").read_text(encoding="utf-8"), "a tarefa fica pronta na fila\n")
        self.assertIn("status: done\nmilestone: none\n", (d / "versions/v1.0.0/tasks/T001-a.md").read_text(encoding="utf-8"))
        self.assertIn("- status: done\n- depends on: none\n", (d / "versions/v1.0.0/plans/T001.md").read_text(encoding="utf-8"))
        s = self.script("project.py", "status")
        self.assertRegex(s, r"phase: live .* versão: v1.1.0 .* publicada: v1.0.0")
        self.assertNotIn("Avisos", s)

    def test_adotar(self):
        (self.jogo / "Assets/a.cs").write_text("// TODO: arrumar arquivos\n")
        g = lambda *a: subprocess.run(["git", "-c", "user.name=a", "-c", "user.email=a@a", *a], cwd=self.jogo, capture_output=True, check=True)
        g("init", "-q"), g("add", "."), g("commit", "-qm", "x"), g("tag", "v1.2")
        a = AQUI / "skills/game-adopt/scripts/adopt.py"
        for x in ("analyze", "apply"):
            r = subprocess.run([sys.executable, str(a), x], cwd=self.jogo, capture_output=True, text=True, encoding="utf-8")
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        t = (self.jogo / "docs/technical/survey.md").read_text(encoding="utf-8")
        self.assertIn("## Não olhei\nA completar", t)
        self.assertIn("arrumar arquivos", t)
        self.assertIn("working_version: v1.3.0", (self.jogo / "docs/STATUS.md").read_text(encoding="utf-8"))

    def test_escolhas_erradas(self):
        self.roda("--para", "gpt", ok=False)
        self.roda("--pular", "nada", "--para", "claude", ok=False)
        self.assertEqual(self.skills(".claude"), 0)


if __name__ == "__main__":
    unittest.main()
