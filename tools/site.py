#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Refaz o site em docs/ a partir do que está no repositório: skills, versão e o exemplo.

  uv run tools/site.py           escreve docs/index.html e docs/exemplo/a-sopa-do-rei.html
  uv run tools/site.py --check   só diz se o site está em dia (sai com 1 se não)

As cores e as fontes vieram do color-and-type e ficam em docs/fonts/.
"""
import csv, html, json, pathlib, re, shutil, subprocess, sys, tempfile

RAIZ = pathlib.Path(__file__).resolve().parents[1]
DOCS, REPO, SITE = RAIZ / "docs", "https://github.com/SawCunha/game-production-skills", "https://sawcunha.github.io/game-production-skills/"
EXEMPLO, CENA = RAIZ / "examples/a-sopa-do-rei", "S6"
sys.dont_write_bytecode = True
sys.path.insert(0, str(RAIZ / "skills/game-maestro/scripts"))
sys.path.insert(0, str(RAIZ))
import docs as indice  # noqa: E402
import install  # noqa: E402

e = html.escape
ler = lambda f: f.read_text(encoding="utf-8")


def historia():
    """A página da história, feita pela própria book.py em uma cópia."""
    with tempfile.TemporaryDirectory() as t:
        shutil.copytree(EXEMPLO / "docs", pathlib.Path(t) / "docs")
        r = subprocess.run([sys.executable, str(RAIZ / "skills/gd-story/scripts/book.py"), "build", "--root", t], capture_output=True, text=True, encoding="utf-8")
        assert r.returncode == 0, r.stdout + r.stderr
        texto, total = indice.indice(pathlib.Path(t))
        return ler(pathlib.Path(t) / "docs/design/story/storybook.html"), texto


def cortes(pagina):
    s = re.search(rf'id="{CENA}">(.*?)(?=<section|<h2 id=|<div id="S\d|id="S7")', pagina, re.S)[1]
    saida = []
    for ms, som, corpo in re.findall(r'<div class="qd" data-ms="(\d+)" data-som="([^"]*)">(.*?)</div>', s, re.S):
        svg, resto = corpo.split("</svg>", 1)
        saida.append({"svg": svg + "</svg>", "ms": int(ms), "som": html.unescape(som), "acao": html.unescape(re.search(r"</p><p>(.*?)</p>", resto, re.S)[1]),
                      "falas": [{"n": int(n), "quem": html.unescape(q), "texto": html.unescape(x)} for n, q, x in re.findall(r'data-p="(\d+)" data-q="([^"]*)" data-t="([^"]*)"', resto)]})
    assert len(saida) > 5, "não achei os cortes do storyboard"
    return saida


def fio(quadros):
    d = EXEMPLO / "docs/design"
    cena, conceito = ler(d / f"story/scenes/{CENA}.md"), ler(d / "concept.md")
    pega = lambda padrao, t: re.search(padrao, t, re.M | re.S)[1].strip()
    trama = " ".join(re.split(r"(?<=\.) ", pega(r"## Trama\n+(.*?)\n\n", cena))[3:7])
    falas = [x for x in csv.DictReader(ler(d / "story/lines.csv").splitlines()) if x["scene"] == CENA]
    tarefa = next((EXEMPLO / "docs/versions").rglob("T001*.md"))
    criterio = re.findall(r"^- \[ \] (.+)$", ler(tarefa), re.M)[5]
    frase = pega(r"^[*-]* ?\**Frase:?\**:? *(.*?)$", ler(d / "story/story.md"))
    partes = [("O pedido", "A pessoa conta o que já tem na cabeça.", "concept.md", f"<blockquote>{e(pega(r'# Pedido da pessoa\n(.*)', conceito))}</blockquote>"),
              ("A história", "Escritores trazem opções separados. A pessoa escolhe.", "story/story.md", f"<p>{e(frase)}</p>"),
              ("O roteiro da cena", "Um arquivo por cena.", f"story/scenes/{CENA}.md", f"<p>{e(trama)}</p>"),
              ("As falas", "Uma por linha, com a intenção para quem dubla e traduz.", "story/lines.csv", "<ul>" + "".join(f"<li><b>{e(x['speaker'])}:</b> {e(x['text'])}</li>" for x in falas) + "</ul>"),
              ("O storyboard", "Esboço em 2D, câmera, som e tempo.", f"story/storyboards/{CENA}.md", '<div class="tres tela">' + "".join(quadros[i]["svg"] for i in (1, 5, 10)) + '</div><p>Os cortes 2, 6 e 11. A cena inteira toca no <a href="#quadro">alto desta página</a>.</p>'),
              ("A tarefa", "Cada critério dá para testar.", "versions/v0.1.0/tasks/T001", f"<p>{e(criterio).replace(chr(96), '')}</p>")]
    return "".join(f'<div><div><h3>{t}</h3><p>{p}</p><code class="arq">{a}</code></div><div>{x}</div></div>' for t, p, a, x in partes)


def lista():
    """As skills de docs/skills.md, em grupos. Erra se faltar alguma."""
    minhas = {p.name for p in (RAIZ / "skills").iterdir() if (p / "SKILL.md").exists()}
    usos = {x["skill"]: x for x in csv.DictReader(ler(RAIZ / "tools/pedidos.csv").splitlines())}
    assert set(usos) == minhas, f"tools/pedidos.csv: confira {sorted(set(usos) ^ minhas)}"
    t, vistas, saida = ler(DOCS / "skills.md").split("## Como a maestro")[0], set(), []
    for titulo, corpo in re.findall(r"^\*\*(.+?)\*\*.*?\n((?:- .+\n?)+)", t, re.M):
        linhas = []
        for item in corpo.strip().splitlines():
            nomes, base = [], ""
            cabeca, _, texto = item[2:].partition(": ")
            for n in re.findall(r"`([\w-]+)`", cabeca):
                base = base or re.match(r"(unity-editor|unreal-editor)?", n)[0]
                nomes.append(base + n if n.startswith("-") else n)
            nomes = [n for n in nomes if n in minhas]
            vistas |= set(nomes)
            for n in nomes:
                diz = texto or usos[n]["faz"]
                assert diz, f"falta dizer o que a {n} faz"
                linhas.append(f'<li data-n="1"><code>{n}</code>: {e(diz).replace("`", "")}<q>{e(usos[n]["pedido"])}</q></li>')
        if linhas:
            saida.append(f'<div class="gr"><h3>{e(titulo)}</h3><ul>{"".join(linhas)}</ul></div>')
    assert vistas == minhas, f"docs/skills.md não cita: {sorted(minhas - vistas)}"
    return "".join(saida), len(minhas)


def parceiras():
    """Os pacotes de outros autores, do mesmo arquivo que o instalador lê."""
    d = json.loads(ler(RAIZ / "skills/game-maestro/references/repositories.json"))
    onde = {"comum": "Unity e Unreal", "unity": "Unity", "unreal": "Unreal"}
    linha = lambda v: (f'<li data-n="{len(v["skills"])}"><a href="{e(v["url"].removesuffix(".git"))}">{e(v["autor"])}</a>: {e(v["para"])}'
                       f'<span class="r"> {onde[v["grupos"][0]]}, {len(v["skills"])} skill{"s" * (len(v["skills"]) > 1)}, {e(v["licenca"])}</span></li>')
    fora = [v for v in d.values() if v["autor"] != "SawCunha"]
    grupos = (("Das próprias empresas", [v for v in fora if v["oficial"]]), ("Da comunidade", [v for v in fora if not v["oficial"]]), ("Do mesmo autor deste conjunto", [v for v in d.values() if v not in fora]))
    conta = lambda g: sum(len(install.para_engine(v["skills"], g)) for v in d.values() if v["grupos"][0] in ("comum", g))
    return "".join(f'<div class="gr"><h3>{t}</h3><ul>{"".join(map(linha, x))}</ul></div>' for t, x in grupos), len(fora), conta("unity"), conta("unreal")


def tokens(texto_indice):
    """Ler tudo, contra ler o índice, a cena, as falas dela e as duas fichas."""
    raiz = EXEMPLO
    tudo = sum(indice.tokens(ler(f)) for f, r in indice.atuais(raiz))
    biblia = ler(raiz / "docs/design/story/bible.md")
    fichas = "".join("\n".join(biblia.splitlines()[a[2] - 1:a[3]]) for a in indice.secoes(biblia) if a[1] in ("Nazário", "Rei Baltasar"))
    falas = "\n".join(x for x in ler(raiz / "docs/design/story/lines.csv").splitlines() if x.startswith((f"{CENA}_", "id,")))
    return tudo, indice.tokens(texto_indice["INDEX.md"] + ler(raiz / f"docs/design/story/scenes/{CENA}.md") + falas + fichas)


def montar():
    pagina, texto_indice = historia()
    q, (itens, total), (tudo, so) = cortes(pagina), lista(), tokens(texto_indice)
    parc, autores, na_unity, na_unreal = parceiras()
    milhar = lambda n: f"{round(n, -2):,}".replace(",", ".")
    troca = {"TOTAL": total, "SITE": SITE, "REPO": REPO, "PRIMEIRO": q[0]["svg"], "LEGENDA": e(q[0]["acao"]), "CORTES": len(q), "FIO": fio(q), "TUDO": milhar(tudo), "SO": milhar(so), "PCT": round(100 * so / tudo),
             "LISTA": itens, "PARCEIRAS": parc, "PACOTES": autores, "NAUNITY": na_unity, "NAUNREAL": na_unreal, "VERSAO": ler(RAIZ / "VERSION").strip(), "DADOS": json.dumps(q, ensure_ascii=False).replace("</", "<\\/")}
    t = ler(RAIZ / "tools/site.html")
    for k, v in troca.items():
        t = t.replace(f"@@{k}@@", str(v))
    assert "@@" not in t
    return {DOCS / "index.html": t, DOCS / "exemplo/a-sopa-do-rei.html": pagina}


def main():
    velhos = [f for f, t in montar().items() if not f.exists() or ler(f) != t]
    if "--check" in sys.argv:
        sys.exit(f"Site velho: rode uv run tools/site.py ({', '.join(f.name for f in velhos)})" if velhos else 0)
    for f, t in montar().items():
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(t, encoding="utf-8", newline="\n")
    print("Site em dia." if not velhos else f"Atualizado: {', '.join(f.name for f in velhos)}")


if __name__ == "__main__":
    for x in (sys.stdout, sys.stderr):
        x.reconfigure(encoding="utf-8")
    main()
