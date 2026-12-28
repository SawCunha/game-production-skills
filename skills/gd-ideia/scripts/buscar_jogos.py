#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Procura jogos parecidos na Steam, no GitHub e na App Store.

  uv run buscar_jogos.py "lose on purpose" "let the king win" [--em steam github apple] [--n 8] [--saida arquivo.json]

Só lê páginas públicas. Não dá veredito: lista candidatos para você abrir e comparar.
GITHUB_TOKEN no ambiente aumenta o limite do GitHub. Sai com código 2 se alguma fonte falhou.
"""
import argparse
import datetime
import html
import json
import os
import pathlib
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

HOJE = datetime.date.today()


def pegar(url, params, cab=None):
    req = urllib.request.Request(f"{url}?{urllib.parse.urlencode(params)}", headers={"User-Agent": "gd-ideia/1.0", **(cab or {})})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.load(r)


def steam(termo, n):
    d = pegar("https://store.steampowered.com/api/storesearch/", {"term": termo, "l": "english", "cc": "US"})
    return [{"id": f"steam:{i['id']}", "app": i["id"], "nome": i["name"], "link": f"https://store.steampowered.com/app/{i['id']}/"}
            for i in d.get("items", []) if i.get("type", "app") == "app"][:n]


def detalhar_steam(j):
    d = pegar("https://store.steampowered.com/api/appdetails", {"appids": j["app"], "l": "english"}).get(str(j["app"])) or {}
    d = d.get("data") or {}
    if d.get("type") not in (None, "game", "demo"):
        return False
    data = d.get("release_date") or {}
    j["situacao"] = "situação não informada" if not d else f"em breve ({data.get('date') or 'sem data'})" if data.get("coming_soon") else f"lançado {data.get('date', '')}".strip()
    j["resumo"] = html.unescape(d.get("short_description", ""))
    n = (d.get("recommendations") or {}).get("total")
    j["interesse"] = f"{n} avaliações" if n else "poucas ou nenhuma avaliação"
    return True


def github(termo, n):
    cab = {"Accept": "application/vnd.github+json"}
    if os.environ.get("GITHUB_TOKEN"):
        cab["Authorization"] = "Bearer " + os.environ["GITHUB_TOKEN"]
    d = pegar("https://api.github.com/search/repositories", {"q": f"{termo} game in:name,description,topics", "per_page": n}, cab)
    fora = []
    for i in d.get("items", []):
        dias = (HOJE - datetime.date.fromisoformat(i["pushed_at"][:10])).days
        estado = "arquivado" if i.get("archived") else "ativo" if dias <= 183 else "parado" if dias > 365 else "pouco ativo"
        lic = (i.get("license") or {}).get("spdx_id") or "sem licença"
        fora.append({"id": f"github:{i['full_name']}", "nome": i["full_name"], "link": i["html_url"], "situacao": f"{estado}, última mudança {i['pushed_at'][:10]}",
                     "interesse": f"{i['stargazers_count']} estrelas, {lic}", "resumo": i.get("description") or ""})
    return fora


def apple(termo, n):
    d = pegar("https://itunes.apple.com/search", {"term": termo, "entity": "software", "limit": 25, "country": "us"})
    return [{"id": f"apple:{i['trackId']}", "nome": i["trackName"], "link": i["trackViewUrl"].split("?")[0],
             "situacao": f"lançado {i.get('releaseDate', '')[:10]}, atualizado {i.get('currentVersionReleaseDate', '')[:10]}",
             "interesse": f"{i.get('userRatingCount', 0)} notas", "resumo": i.get("description", "")}
            for i in d.get("results", []) if i.get("primaryGenreName") == "Games"][:n]


FONTES = {"steam": steam, "github": github, "apple": apple}


def erro(e):
    if isinstance(e, urllib.error.HTTPError):
        return f"HTTP {e.code}" + (" (limite de buscas ou acesso recusado: espere um minuto e tente de novo)" if e.code in (403, 429) else "")
    return str(getattr(e, "reason", e))[:120]


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("termos", nargs="+")
    p.add_argument("--em", nargs="+", choices=list(FONTES), default=list(FONTES))
    p.add_argument("--n", type=int, default=8, help="máximo por termo e fonte (padrão 8)")
    p.add_argument("--detalhes", type=int, default=25, help="quantos da Steam detalhar (padrão 25)")
    p.add_argument("--saida", help="grava tudo em JSON")
    a = p.parse_args()
    if not 1 <= a.n <= 50 or a.detalhes < 0:
        p.error("--n vai de 1 a 50, e --detalhes não pode ser negativo")
    termos = list(dict.fromkeys(t.strip() for t in a.termos if t.strip()))
    if not termos:
        p.error("diga pelo menos um termo")
    achados, buscas, falhas = {}, [], []
    for fonte in a.em:
        for k, t in enumerate(termos):
            if k:
                time.sleep(7 if fonte == "github" and not os.environ.get("GITHUB_TOKEN") and len(termos) > 9 else 1)
            try:
                rs = FONTES[fonte](t, a.n)
            except (OSError, ValueError, KeyError) as e:
                falhas.append(f"{fonte}: \"{t}\": {erro(e)}")
                buscas.append({"termo": t, "onde": fonte, "resultado": "FALHOU"})
                continue
            buscas.append({"termo": t, "onde": fonte, "resultado": len(rs)})
            for r in rs:
                achados.setdefault(r["id"], {**r, "fonte": fonte, "termos": []})["termos"].append(t)
    ordem = sorted(achados.values(), key=lambda j: (a.em.index(j["fonte"]), -len(j["termos"])))
    for j in [x for x in ordem if x["fonte"] == "steam"][: a.detalhes]:
        try:
            if not detalhar_steam(j):
                ordem.remove(j)
        except (OSError, ValueError, KeyError) as e:
            j["situacao"] = f"detalhes falharam: {erro(e)}"
        time.sleep(.4)
    for fonte in a.em:
        js = [j for j in ordem if j["fonte"] == fonte]
        print(f"\n== {fonte}: {len(js)} candidato(s)")
        for j in js:
            print(f"- {j['nome']} | {j.get('situacao', 'não detalhado')} | {j.get('interesse', '')}\n  {j['link']}")
            if j.get("resumo"):
                print("  " + " ".join(j["resumo"].split())[:160])
    vazias = [f"{b['onde']}: \"{b['termo']}\"" for b in buscas if b["resultado"] == 0]
    if vazias:
        print("\nSem resultado: " + "; ".join(vazias))
    if falhas:
        print("\nNÃO CONSEGUI OLHAR (não é o mesmo que não existir):\n  " + "\n  ".join(falhas))
    print(f"\n{len(buscas) - len(falhas)} busca(s) feitas. Faltam itch.io, game jams, Google Play, consoles e jogos em desenvolvimento: procure na web.")
    if a.saida:
        s = pathlib.Path(a.saida)
        s.parent.mkdir(parents=True, exist_ok=True)
        s.write_text(json.dumps({"data": HOJE.isoformat(), "buscas": buscas, "falhas": falhas, "achados": ordem}, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"Gravado em {s}")
    sys.exit(2 if falhas else 0)


if __name__ == "__main__":
    main()
