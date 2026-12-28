#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Simula o saldo dos recursos de um jogo, passo a passo.

Uso:
  uv run simular_economia.py economia.json --passos 20
  uv run simular_economia.py economia.json --passos 20 --ganho 0.7 --ganho-em sucata

Cada fluxo do JSON aceita:
  nome, recurso, valor (positivo = fonte, negativo = dreno)
  cresce_por_passo   0.10 = cresce 10% a cada passo (composto)
  variacao           0.15 = sorteia entre -15% e +15%
  a_cada             5 = só acontece nos passos 5, 10, 15...
  a_partir_de        primeiro passo em que vale
  se_saldo_minimo    só acontece se o saldo do próprio recurso for pelo menos isso
  exige              {"outro_recurso": 10} = só acontece se houver isso
Os fluxos rodam na ordem do arquivo. --ganho multiplica só as fontes
(0.7 = jogador ruim, 1.3 = ótimo). Se a IA também tem recursos, diga em
--ganho-em quais são do jogador, para não mudar os dois lados juntos.
Só usa a biblioteca padrão.
"""
import argparse
import json
import random
import sys


def rodar(dados, passos, ganho, do_jogador, rng):
    saldo = {r: float(c.get("inicial", 0)) for r, c in dados["recursos"].items()}
    historico, negados, perdido = [], {}, {}
    for passo in range(1, passos + 1):
        for f in dados["fluxos"]:
            r, nome = f["recurso"], f["nome"]
            if passo < f.get("a_partir_de", 1) or passo % f.get("a_cada", 1):
                continue
            if saldo[r] < f.get("se_saldo_minimo", float("-inf")):
                continue
            if any(saldo[o] < q for o, q in f.get("exige", {}).items()):
                continue
            v = f["valor"] * (1 + f.get("cresce_por_passo", 0)) ** (passo - 1)
            var = f.get("variacao", 0)
            v *= 1 + rng.uniform(-var, var) if var else 1
            if v > 0 and r in do_jogador:
                v *= ganho
            if saldo[r] + v < 0:
                negados.setdefault(nome, []).append(passo)
                continue
            novo = saldo[r] + v
            teto = dados["recursos"][r].get("teto")
            if teto is not None and novo > teto:
                perdido[r] = perdido.get(r, 0) + novo - teto
                novo = teto
            saldo[r] = novo
        historico.append(dict(saldo))
    return historico, negados, perdido


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("json")
    p.add_argument("--passos", type=int, default=20)
    p.add_argument("--ganho", type=float, default=1.0)
    p.add_argument("--ganho-em", action="append", metavar="RECURSO", help="recursos do jogador (padrão: todos)")
    p.add_argument("--rodadas", type=int, default=200)
    p.add_argument("--semente", type=int, default=1)
    a = p.parse_args()
    if a.passos < 1 or a.rodadas < 1:
        sys.exit("Erro: --passos e --rodadas precisam ser pelo menos 1.")
    try:
        with open(a.json, encoding="utf-8") as f:
            dados = json.load(f)
        for fl in dados["fluxos"]:
            for r in [fl["recurso"], *fl.get("exige", {})]:
                if r not in dados["recursos"]:
                    sys.exit(f"Erro: o fluxo '{fl['nome']}' usa o recurso '{r}', que não existe.")
            fl["valor"] + 0
    except (KeyError, json.JSONDecodeError, TypeError) as e:
        sys.exit(f"Erro no JSON: {e!r}")

    do_jogador = set(a.ganho_em or dados["recursos"])
    if do_jogador - set(dados["recursos"]):
        sys.exit(f"Erro: --ganho-em usa recurso que não existe: {', '.join(do_jogador - set(dados['recursos']))}.")
    rng = random.Random(a.semente)
    execs = [rodar(dados, a.passos, a.ganho, do_jogador, rng) for _ in range(a.rodadas)]
    nomes = list(dados["recursos"])
    print(f"{a.rodadas} rodadas, ganho x{a.ganho}. Cada célula: média (mínimo a máximo)\n")
    print("passo  " + "".join(f"{n:>28}" for n in nomes))
    for i in range(a.passos):
        linha = f"{i + 1:>5}  "
        for n in nomes:
            vs = [e[0][i][n] for e in execs]
            linha += f"{f'{sum(vs) / len(vs):.0f} ({min(vs):.0f} a {max(vs):.0f})':>28}"
        print(linha)

    print("\nGastos que não couberam no saldo (% das rodadas em que falhou ao menos uma vez):")
    falhas = {}
    for _, neg, _ in execs:
        for n in neg:
            falhas[n] = falhas.get(n, 0) + 1
    for n, q in falhas.items():
        print(f"  {n}: {q / a.rodadas:.0%}")
    if not falhas:
        print("  nenhum")
    for n in nomes:
        perda = sum(e[2].get(n, 0) for e in execs) / a.rodadas
        if perda:
            print(f"Desperdício por causa do teto em {n}: média de {perda:.0f}")


if __name__ == "__main__":
    main()
