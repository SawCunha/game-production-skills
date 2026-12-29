#!/usr/bin/env python3
"""Testa a parte do painel da Unity que grava as fichas, com o .NET, e o panel.py. Sem dotnet, pula a primeira."""
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

AQUI = pathlib.Path(__file__).resolve().parent
PACOTE = AQUI / "skills/game-test-rounds/assets/unity/com.sawcunha.playtest-notes"
SCRIPTS = AQUI / "skills/game-maestro/scripts"
PROGRAMA = """
using System;
using SawCunha.PlaytestNotes;
var note = new PlaytestNote { text = args[2], severity = args[3], date = "2026-12-29 11:40:00", version = "0.1", fromBuild = true, platform = "LinuxPlayer",
    scenes = "Fase|1", gameTime = 83.5f, frame = 4990, unity = "6000.3", device = "Linux", graphics = "GPU", screen = "1280x720", errors = new[] { "NullReference @ Tower.Sell" } };
string root = FixWriter.FindRoot(args[0]);
Console.WriteLine(root == null ? "NONE" : FixWriter.Write(root, note, args[1], GitHead.Read(root)));
"""


class Painel(unittest.TestCase):
    def setUp(self):
        t = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(t.cleanup)
        self.tmp = pathlib.Path(t.name)
        self.jogo = self.tmp / "jogo"
        (self.jogo / "ProjectSettings").mkdir(parents=True)
        (self.jogo / "ProjectSettings/ProjectVersion.txt").write_text("m_EditorVersion: 6000.3.1f1\n")

    def roda(self, *a, ok=True):
        r = subprocess.run([str(x) for x in a], cwd=self.jogo, capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(r.returncode == 0, ok, r.stdout + r.stderr)
        return r.stdout + r.stderr

    def py(self, nome, *a, **k):
        return self.roda(sys.executable, SCRIPTS / nome, *a, **k)

    @unittest.skipUnless(shutil.which("dotnet"), "sem dotnet")
    def test_ficha(self):
        maior = self.roda("dotnet", "--version").split(".")[0]
        p = self.tmp / "prog"
        p.mkdir()
        (p / "Program.cs").write_text(PROGRAMA, encoding="utf-8")
        fontes = "".join(f'<Compile Include="{PACOTE / x}"/>' for x in ("Runtime/PlaytestNote.cs", "Editor/FixWriter.cs", "Editor/GitHead.cs"))
        (p / "prog.csproj").write_text(f'<Project Sdk="Microsoft.NET.Sdk"><PropertyGroup><OutputType>Exe</OutputType><TargetFramework>net{maior}.0</TargetFramework><LangVersion>9</LangVersion></PropertyGroup><ItemGroup>{fontes}</ItemGroup></Project>', encoding="utf-8")
        self.roda("dotnet", "build", p, "-o", p / "out", "--nologo", "-v", "q")
        anota = lambda texto, gravidade="high", imagem="": self.roda("dotnet", p / "out/prog.dll", self.jogo, imagem, texto, gravidade).strip()

        self.assertEqual(anota("x"), "NONE")  # sem docs/, a anotação espera
        self.py("project.py", "init")
        for c in (["init", "-q"], ["-c", "user.name=a", "-c", "user.email=a@a", "commit", "-q", "--allow-empty", "-m", "x"]):
            self.roda("git", *c)
        commit = self.roda("git", "rev-parse", "HEAD").strip()
        self.py("project.py", "new", "fix", "Outra")
        self.py("rounds.py", "new", "Loja", "--build", commit[:7])
        png = self.tmp / "a.png"
        png.write_bytes(b"png")
        f = pathlib.Path(anota("Vendi a torre | não voltou dinheiro", imagem=png))
        self.assertEqual(f.name, "C002-vendi-a-torre-nao-voltou-dinheiro.md")
        t = f.read_text(encoding="utf-8")
        for x in ("severity: high", "source: panel", "## O que acontece", "jogo compilado", commit, "83.5", "NullReference @ Tower.Sell", ".skills-jogo/evidence/C002.png"):
            self.assertIn(x, t)
        self.assertEqual((self.jogo / ".skills-jogo/evidence/C002.png").read_bytes(), b"png")
        # as mesmas seções que o project.py escreve, na mesma ordem
        modelo = next(self.jogo.glob("docs/versions/*/fixes/C001*")).read_text(encoding="utf-8")
        self.assertEqual(re.findall("^## .*", t, re.M), re.findall("^## .*", modelo, re.M))
        s = self.py("rounds.py", "check", "R01")
        self.assertRegex(s, r"K5\s+fail\s+human.*C002")
        s = self.py("project.py", "status")
        self.assertIn("Correções: backlog 2", s)
        self.assertNotIn("Avisos", s)
        # outro commit não entra na rodada, e o idioma segue a configuração
        self.roda("git", "-c", "user.name=a", "-c", "user.email=a@a", "commit", "-q", "--allow-empty", "-m", "y")
        (self.jogo / ".skills-jogo/config.toml").write_text('[core]\ndocument_output_language = "English"\n', encoding="utf-8")
        self.assertIn("## What happens", pathlib.Path(anota("???")).read_text(encoding="utf-8"))
        self.assertNotIn("C003", self.py("rounds.py", "check", "R01"))

    def test_instalar(self):
        s = AQUI / "skills/game-test-rounds/scripts/panel.py"
        alvo = self.jogo / "Packages/com.sawcunha.playtest-notes"
        self.assertIn("Não instalado", self.roda(sys.executable, s, "check"))
        self.roda(sys.executable, s, "install")
        (alvo / "Runtime.meta").write_text("a")
        (alvo / "Editor/FixWriter.cs.meta").write_text("b")
        (alvo / "Editor/Velho.cs").write_text("c")
        (alvo / "Editor/Velho.cs.meta").write_text("c")
        self.roda(sys.executable, s, "install")
        self.assertTrue((alvo / "Runtime.meta").exists() and (alvo / "Editor/FixWriter.cs.meta").exists())
        self.assertFalse(list(alvo.rglob("Velho*")))
        self.roda(sys.executable, s, "remove")
        self.assertFalse(alvo.exists())
        alvo.mkdir()
        self.roda(sys.executable, s, "install", ok=False)  # pasta de outra coisa: não mexe
        self.assertIn((AQUI / "VERSION").read_text().strip(), (PACOTE / "package.json").read_text(encoding="utf-8"))


if __name__ == "__main__":
    for x in (sys.stdout, sys.stderr):
        x.reconfigure(encoding="utf-8")
    unittest.main()
