#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Confere o ritmo de uma fase descrita em batidas.

Uso:
  uv run conferir_ritmo.py fase.json
  uv run conferir_ritmo.py fase.json --vazio-max 20 --pico 0.7 --picos-seguidos 2

O JSON tem velocidade_ms, duracao_alvo_min (opcional) e batidas, cada uma com
nome, tipo, intensidade (0 a 1), segundos e distancia_ate_proxima_m.
Os avisos são perguntas para o designer. Só usa a biblioteca padrão.
"""
import argparse
import json
import sys


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("json")
    p.add_argument("--vazio-max", type=float, default=20, help="segundos andando sem batida (padrão 20)")
    p.add_argument("--pico", type=float, default=0.7, help="intensidade que conta como pico (padrão 0.7)")
    p.add_argument("--picos-seguidos", type=int, default=2, help="picos seguidos aceitos (padrão 2)")
    a = p.parse_args()
    try:
        with open(a.json, encoding="utf-8") as f:
            d = json.load(f)
        vel, bs = float(d["velocidade_ms"]), d["batidas"]
        for b in bs:
            b["intensidade"], b["segundos"] = float(b["intensidade"]), float(b["segundos"])
            b["andar"] = float(b.get("distancia_ate_proxima_m", 0)) / vel
            b["nome"], b["tipo"]
    except (KeyError, ValueError, ZeroDivisionError, json.JSONDecodeError) as e:
        sys.exit(f"Erro no JSON: {e!r}")
    if not bs:
        sys.exit("Erro: a fase não tem batidas.")
    if any(not 0 <= b["intensidade"] <= 1 for b in bs):
        sys.exit("Erro: intensidade precisa ficar entre 0 e 1.")

    t, seguidos, avisos = 0.0, 0, []
    print(f"{'início':>7}  {'batida':<18}{'tipo':<11}intensidade")
    for i, b in enumerate(bs):
        print(f"{int(t // 60):>4}:{int(t % 60):02d}  {b['nome'][:17]:<18}{b['tipo'][:10]:<11}"
              f"{'#' * round(b['intensidade'] * 20):<20} {b['intensidade']:.1f}")
        seguidos = seguidos + 1 if b["intensidade"] >= a.pico else 0
        if seguidos > a.picos_seguidos:
            avisos.append(f"'{b['nome']}' é o {seguidos}º pico seguido, sem descanso")
        if b["tipo"] in ("climax", "clímax") and (i == 0 or bs[i - 1]["intensidade"] >= b["intensidade"] / 2):
            avisos.append(f"'{b['nome']}' é o clímax e não vem depois de uma queda clara")
        if b["andar"] > a.vazio_max:
            avisos.append(f"{b['andar']:.0f} s andando depois de '{b['nome']}' sem nada acontecer")
        t += b["segundos"] + b["andar"]
    print(f"\nDuração estimada: {t / 60:.1f} min")
    alvo = d.get("duracao_alvo_min")
    if alvo and abs(t / 60 - alvo) / alvo > 0.25:
        avisos.append(f"duração fora do alvo de {alvo} min em mais de 25%")
    print("\nAvisos:")
    print("\n".join(f"  - {x}" for x in avisos) or "  nenhum")


if __name__ == "__main__":
    main()
