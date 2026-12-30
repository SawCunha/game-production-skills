#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Junta os sons das cenas em uma lista, confere licença, variação e arquivos, e mede o que chegou.

  uv run audio.py create --root .              cria ou atualiza docs/design/audio/sounds.csv com o que as cenas e os storyboards pedem
  uv run audio.py check --root .               som de cena fora da lista, licença, variação, arquivo que falta, uso de IA
  uv run audio.py credits --root .             créditos prontos e o que declarar de IA na loja
  uv run audio.py measure ARQUIVOS [--loop] [--sheet folha.png]   duração, volume, pico, silêncio e emenda. Pede o ffmpeg

Repetir o create não apaga nada: só acrescenta linhas e atualiza a coluna scenes. Som que a cena chama de dois jeitos vira uma linha só
quando os dois textos estão em names, separados por ponto e vírgula. Só usa a biblioteca padrão.
"""
import argparse
import array
import csv
import glob
import pathlib
import re
import shutil
import subprocess
import sys
import unicodedata

sys.dont_write_bytecode = True
AQUI = pathlib.Path(__file__).resolve().parents[2]
sys.path[:0] = [str(AQUI / "gd-story/scripts"), str(AQUI / "game-maestro/scripts")]
import config  # noqa: E402
import story  # noqa: E402

COLUNAS = ["id", "kind", "level", "names", "says", "scenes", "variations", "together", "files", "origin", "author", "license", "url", "tool", "state", "note"]
TIPOS = {"effect", "ambience", "music", "stinger", "voice"}
ORIGENS = {"made", "library", "hired", "generated", "engine"}
ESTADOS = {"idea", "temp", "ready", "approved", "out"}
SILENCIO = re.compile(r"sil[êe]nci|silence|^(?:nada|nothing|none|nenhum[a]?|mesma|same|segue|continues?)$", re.I)
LISTA = "docs/design/audio/sounds.csv"


def chave(t):
    return re.sub(r"\s+", " ", t or "").strip(" .-—").casefold()


def nomes(r):
    return [chave(x) for x in r["names"].split(";") if chave(x)]


def ler(raiz, precisa=True):
    f = raiz / LISTA
    if not f.exists():
        if precisa:
            sys.exit(f"Erro: não achei {LISTA}. Crie com: audio.py create")
        return []
    with f.open(encoding="utf-8-sig", newline="") as x:
        r = csv.DictReader(x)
        if falta := [c for c in COLUNAS if c not in (r.fieldnames or [])]:
            sys.exit(f"Erro: faltam colunas em sounds.csv: {', '.join(falta)}. O cabeçalho é {','.join(COLUNAS)}")
        return [{c: (v.get(c) or "").strip() for c in COLUNAS} for v in r if any((v.get(c) or "").strip() for c in COLUNAS)]


def pedidos(raiz):
    """{texto: (como está escrito, tipo, [cenas])} do que os roteiros e os storyboards pedem."""
    fora, base = {}, raiz / "docs/design/story"
    # o storyboard repete o som do roteiro com outras palavras: só vale onde a cena não tem roteiro com som
    com_som = set()
    for pasta, primeira in (("scenes", "beat"), ("storyboards", "cut")):
        for f in sorted(base.glob(f"**/{pasta}/*.md")):
            if pasta == "storyboards" and f.stem in com_som:
                continue
            for r in story.tabela(f.read_text(encoding="utf-8-sig", errors="replace"), primeira):
                for coluna, tipo in (("sound", "effect"), ("music", "music")):
                    for x in story.lista(r.get(coluna)):
                        com_som.add(f.stem)
                        if not SILENCIO.search(x.strip(" .")):
                            cenas = fora.setdefault((chave(x), tipo), (x.strip(" ."), tipo, []))[2]
                            if f.stem not in cenas:
                                cenas.append(f.stem)
    return {k[0] if (k[0], "effect") not in fora or k[1] == "effect" else f"{k[0]} ({k[1]})": v for k, v in fora.items()}


def apelido(t, usados):
    t = unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode().lower()
    base = "_".join(re.findall(r"[a-z0-9]+", t)[:4]) or "sound"
    n, i = base, 2
    while n in usados:
        n, i = f"{base}_{i}", i + 1
    return n


def criar(raiz):
    linhas = ler(raiz, precisa=False)
    novo = not (raiz / LISTA).exists()
    pede, quem = pedidos(raiz), {}
    for r in linhas:
        for n in nomes(r):
            quem[n] = r
    cenas, mais = {}, 0
    for k, (texto, tipo, onde) in pede.items():
        r = quem.get(chave(texto))
        if r is None:
            r = dict.fromkeys(COLUNAS, "") | {"id": apelido(texto, {x["id"] for x in linhas}), "kind": tipo, "names": texto, "state": "idea"}
            linhas.append(r)
            quem[chave(texto)] = r
            mais += 1
        cenas.setdefault(id(r), []).extend(c for c in onde if c not in cenas.get(id(r), []))
    for r in linhas:
        if id(r) in cenas:
            r["scenes"] = "; ".join(cenas[id(r)])
        elif r["scenes"]:
            r["scenes"] = ""
    f = raiz / LISTA
    f.parent.mkdir(parents=True, exist_ok=True)
    with f.open("w", encoding="utf-8", newline="") as x:
        w = csv.DictWriter(x, COLUNAS, lineterminator="\n")
        w.writeheader()
        w.writerows(linhas)
    print(f"{'Criado' if novo else 'Atualizado'} {LISTA}: {mais} som(ns) novo(s), {len(linhas)} no total.")
    juntaveis = {}
    for r in linhas:
        for n in nomes(r)[:1]:
            juntaveis.setdefault(n.split()[0], []).append(r["id"])
    if iguais := [ids for ids in juntaveis.values() if len(ids) > 1]:
        print("Talvez sejam o mesmo som. Se forem, junte os textos em names e apague a linha que sobra:\n" + "\n".join("  " + ", ".join(x) for x in iguais))
    if not linhas:
        print("Nenhuma cena tem som escrito. Preencha a lista à mão, ou as colunas Sound e Music dos roteiros.")


def arquivos(raiz, r):
    return sorted({p for g in r["files"].split(";") if g.strip() for p in glob.glob(str(raiz / g.strip()), recursive=True) if pathlib.Path(p).is_file() and not p.endswith((".meta", ".uasset~"))})


def conferir(raiz):
    linhas, erros, avisos = ler(raiz), [], []
    ia = config.ler(raiz)[0]["audio.generative"]
    vistos, quem, donos = set(), {}, {}
    for r in linhas:
        n = r["id"] or "(sem id)"
        if not r["id"] or r["id"] in vistos:
            erros.append(f"{n}: id vazio ou repetido")
        vistos.add(r["id"])
        for c, vale in (("kind", TIPOS), ("state", ESTADOS)):
            if r[c] not in vale:
                erros.append(f"{n}: {c} é {', '.join(sorted(vale))}, e está '{r[c]}'")
        if r["level"] and r["level"] not in "12345":
            erros.append(f"{n}: level vai de 1 (decide) a 5 (música)")
        if r["variations"] and not r["variations"].isdigit():
            erros.append(f"{n}: variations é um número")
        for x in nomes(r):
            if x in quem and quem[x] != n:
                erros.append(f"{n}: '{x}' já é de {quem[x]}")
            quem[x] = n
        if r["state"] == "out":
            continue
        if r["origin"] and r["origin"] not in ORIGENS:
            erros.append(f"{n}: origin é {', '.join(sorted(ORIGENS))}")
        achados = arquivos(raiz, r)
        for a in achados:
            if donos.setdefault(a, n) != n:
                avisos.append(f"{n}: usa o mesmo arquivo que {donos[a]}: {pathlib.Path(a).name}")
        if r["origin"] == "generated":
            if ia == "no":
                erros.append(f"{n}: é som gerado por IA, e a configuração diz audio.generative = \"no\"")
            if not r["tool"]:
                erros.append(f"{n}: diga em tool o gerador, o plano e a data. A licença depende disso")
        licenca = r["license"].lower()
        if re.search(r"\bnc\b|non.?commercial|n[ãa]o.?comercial", licenca):
            erros.append(f"{n}: a licença '{r['license']}' não serve para jogo vendido")
        if re.search(r"\b(nd|sa)\b", licenca):
            avisos.append(f"{n}: a licença '{r['license']}' proíbe mudar o som ou obriga a repassar a mesma licença. Leia antes de usar")
        if r["state"] in ("ready", "approved"):
            if not achados:
                erros.append(f"{n}: está {r['state']} e não achei o arquivo ('{r['files']}')")
            quer = int(r["variations"]) if r["variations"].isdigit() else 0
            if achados and len(achados) < quer:
                erros.append(f"{n}: pede {quer} variações e tem {len(achados)}")
            if not r["origin"] or not r["license"]:
                erros.append(f"{n}: está {r['state']} sem {'origin' if not r['origin'] else 'license'}. Som feito por você: made, own")
            if r["origin"] in ("library", "hired") and not r["author"]:
                erros.append(f"{n}: falta o autor")
            if r["origin"] == "library" and not r["url"]:
                erros.append(f"{n}: falta o endereço de onde veio")
        elif r["state"] == "temp" and achados:
            avisos.append(f"{n}: ainda é som provisório")
        if not r["says"] and r["state"] != "idea":
            avisos.append(f"{n}: o que este som precisa dizer a quem joga? Escreva em says")
    for texto, tipo, onde in pedidos(raiz).values():
        if chave(texto) not in quem:
            erros.append(f"'{texto}' ({', '.join(onde)}) está na cena e fora da lista. Rode create, ou ponha o texto em names")
    for r in linhas:
        if r["scenes"] and r["state"] != "out" and not r["level"]:
            avisos.append(f"{r['id']}: sem level")
    sem = [x for x in avisos if x.endswith("sem level")]
    if len(sem) > 5:
        avisos = [x for x in avisos if x not in sem] + [f"{len(sem)} sons sem level. Comece pelos que quem joga precisa ouvir (1 e 2)"]
    for x in erros:
        print(f"Erro: {x}")
    for x in avisos:
        print(f"Aviso: {x}")
    n = {e: sum(r["state"] == e for r in linhas) for e in ("idea", "temp", "ready", "approved")}
    print(f"{len(linhas)} sons: " + ", ".join(f"{v} {k}" for k, v in n.items()) + ". Se soam bem, só ouvindo.")
    if erros:
        sys.exit(1)


def creditos(raiz):
    linhas = [r for r in ler(raiz) if r["state"] in ("ready", "approved")]
    fora = [r for r in linhas if r["origin"] in ("library", "hired")]
    print("Créditos:" if fora else "Nenhum som de fora está pronto.")
    for autor in sorted({r["author"] for r in fora}):
        for r in (r for r in fora if r["author"] == autor):
            print(f"  {r['id']}, por {autor or '(falta o autor)'}, {r['license'] or '(falta a licença)'}" + (f", {r['url']}" if r["url"] else ""))
    if ia := [r for r in linhas if r["origin"] == "generated"]:
        print("\nGerado com IA. Declare na loja (na Steam, no questionário de conteúdo) e guarde a prova do plano pago:")
        for r in ia:
            print(f"  {r['id']} ({r['kind']}): {r['tool']}")


def rodar(*args):
    return subprocess.run(args, capture_output=True, text=True, encoding="utf-8", errors="replace")


def medir(a):
    if not shutil.which("ffmpeg") or not shutil.which("ffprobe"):
        sys.exit("Erro: instale o ffmpeg. Windows: winget install Gyan.FFmpeg. macOS: brew install ffmpeg. Linux: pelo gerenciador de pacotes.")
    lista = [p for g in a.arquivos for p in (sorted(glob.glob(g, recursive=True)) or [g])]
    ruins, volumes, duracoes = 0, [], []
    for p in lista:
        if not pathlib.Path(p).is_file():
            sys.exit(f"Erro: não achei {p}.")
        d = rodar("ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "stream=channels,sample_rate:format=duration", "-of", "default=nw=1", p).stdout
        d = dict(x.split("=", 1) for x in d.splitlines() if "=" in x)
        if "channels" not in d:
            sys.exit(f"Erro: {p} não é um arquivo de som que o ffmpeg leia.")
        dur = float(d.get("duration") or 0)
        t = rodar("ffmpeg", "-hide_banner", "-nostats", "-i", p, "-af", "silencedetect=n=-60dB:d=0.02,ebur128=peak=true", "-f", "null", "-").stderr
        fim = t[t.rfind("Summary:"):]
        num = lambda padrao, onde: float(m[1]) if (m := re.search(padrao, onde)) else None
        lufs, pico = num(r"I:\s+(-?[\d.]+) LUFS", fim), num(r"Peak:\s+(-?[\d.]+) dBFS", fim)
        silencios = [(float(x), float(y) if y else dur) for x, y in re.findall(r"silence_start: (-?[\d.]+)(?:.*?silence_end: ([\d.]+))?", t, re.S)]
        antes = next((y for x, y in silencios if x <= 0.001), 0)
        depois = next((dur - x for x, y in silencios if y >= dur - 0.02 and x > 0.001), 0)
        curto = dur < 0.4  # o LUFS precisa de 0,4 s de som
        nota = []
        if pico is None or pico < -70:
            nota.append("mudo")
        elif pico > -0.1:
            nota.append(f"estoura (pico {pico:+.1f} dB): baixe e exporte de novo")
        if antes > 0.03 and "mudo" not in nota:
            nota.append(f"{antes * 1000:.0f} ms de silêncio no começo: o som responde atrasado")
        if depois > 0.5:
            nota.append(f"{depois:.1f} s de silêncio no fim")
        if a.loop:
            pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", "1", "-f", "s16le", "-"], capture_output=True).stdout
            s = array.array("h", pcm[:len(pcm) // 2 * 2])
            if len(s) > 4000:
                perto = [abs(s[i + 1] - s[i]) for i in [*range(2000), *range(len(s) - 2001, len(s) - 1)]]
                salto, normal = abs(s[0] - s[-1]), max(sorted(perto)[int(len(perto) * 0.99)], 60)
                if salto > normal * 3:
                    nota.append("a emenda da repetição estala")
            if p.lower().endswith(".mp3"):
                nota.append("MP3 põe silêncio nas pontas e quebra a repetição: use WAV ou OGG")
        ruins += bool(nota)
        if lufs is not None and lufs > -69 and not curto:
            volumes.append(lufs)
        duracoes.append(dur)
        volume = "curto" if curto else f"{lufs:.1f} LUFS" if lufs is not None and lufs > -69 else "-"
        print(f"{pathlib.Path(p).name}: {dur:.2f} s, {d['channels']} canal(is), {int(d['sample_rate']) / 1000:g} kHz, {volume}, pico {pico if pico is not None else '-'} dB" + "".join(f"\n  Aviso: {x}" for x in nota))
    if not a.loop and len(volumes) > 1 and max(volumes) - min(volumes) > 3:
        print(f"Aviso: entre o mais alto e o mais baixo há {max(volumes) - min(volumes):.1f} LU. Variações do mesmo som ficam até 3")
    if a.loop and len(duracoes) > 1 and max(duracoes) - min(duracoes) > 0.001:
        print("Aviso: as camadas têm durações diferentes e vão se desencontrar")
    if a.folha:
        n = len(lista)
        entradas = [x for p in lista for x in ("-i", p)]
        filtro = ";".join(f"[{i}:a]showspectrumpic=s=900x200:legend=0:scale=log:fscale=log[v{i}]" for i in range(n))
        filtro += (";" + "".join(f"[v{i}]" for i in range(n)) + f"vstack=inputs={n}[o]") if n > 1 else ";[v0]null[o]"
        r = rodar("ffmpeg", "-v", "error", "-y", *entradas, "-filter_complex", filtro, "-map", "[o]", "-frames:v", "1", a.folha)
        if r.returncode:
            sys.exit(f"Erro: não fiz a folha. {r.stderr[:300]}")
        print(f"Folha em {a.folha}, um som por faixa, de cima para baixo na ordem acima: tempo na horizontal, agudo em cima.")
    print("Medido. Se é bom, cansa ou se ouve no meio da partida, só uma pessoa diz.")
    if ruins and a.rigido:
        sys.exit(1)


def main():
    for x in (sys.stdout, sys.stderr):
        x.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="acao", required=True)
    for n in ("create", "check", "credits"):
        s.add_parser(n).add_argument("--root", dest="raiz", default=".")
    m = s.add_parser("measure")
    m.add_argument("arquivos", nargs="+")
    m.add_argument("--loop", action="store_true", help="confere também a emenda e se as camadas têm a mesma duração")
    m.add_argument("--sheet", dest="folha", help="PNG com o desenho de cada som, para a IA comparar")
    m.add_argument("--strict", dest="rigido", action="store_true", help="sai com erro se houver aviso em algum arquivo")
    a = p.parse_args()
    if a.acao == "measure":
        return medir(a)
    {"create": criar, "check": conferir, "credits": creditos}[a.acao](pathlib.Path(a.raiz))


if __name__ == "__main__":
    main()
