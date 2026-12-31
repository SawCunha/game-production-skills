#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Quanto o jogo custa e quantas cópias pagam a conta.

  uv run cost.py --hours 800 --rate 40 --expenses 6000 --price 30
  uv run cost.py --hours 800 --rate 40 --expenses 6000 --price 30 --discount 35 --share 40 --sold 200 1000 5000

É uma conta de planejamento, e não uma previsão de venda nem conselho de imposto. Troque cada porcentagem pela sua.
"""
import argparse
import math
import sys


def dinheiro(v, moeda):
    s = f"{abs(v):,.2f}" if abs(v) < 100 else f"{abs(v):,.0f}"
    return ("-" if v < 0 else "") + f"{moeda} " + s.replace(",", "x").replace(".", ",").replace("x", ".")


def por_copia(a):
    """O que sobra de uma cópia, passo a passo."""
    passos, v = [("preço na página", a.price)], a.price
    for nome, taxa in (("desconto médio, com preço regional", a.discount), ("devoluções", a.refunds), ("parte da loja", a.store), ("parte da publicadora", a.share), ("imposto", a.tax)):
        if taxa:
            v *= 1 - taxa / 100
            passos.append((f"menos {nome} ({taxa:g}%)", v))
    return passos, v


def main():
    for x in (sys.stdout, sys.stderr):
        x.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--hours", type=float, required=True, help="horas de trabalho até lançar, de todo mundo que não recebe")
    p.add_argument("--rate", type=float, default=0, help="quanto vale a sua hora")
    p.add_argument("--expenses", type=float, default=0, help="o que sai do bolso: taxas, arte, som, tradução, aparelhos")
    p.add_argument("--price", type=float, required=True, help="preço na página")
    p.add_argument("--discount", type=float, default=35, help="%% de queda do preço médio, por promoção e preço regional. 35 é palpite")
    p.add_argument("--refunds", type=float, default=10, help="%% de devoluções. 10 é palpite")
    p.add_argument("--store", type=float, default=30, help="%% da loja")
    p.add_argument("--share", type=float, default=0, help="%% da publicadora, sobre o que sobra da loja")
    p.add_argument("--tax", type=float, default=15, help="%% de imposto. 15 é palpite: pergunte ao contador")
    p.add_argument("--sold", type=int, nargs="*", default=[100, 500, 2000, 10000], help="quantidades para comparar")
    p.add_argument("--currency", default="R$")
    a = p.parse_args()
    if a.price <= 0 or min(a.hours, a.rate, a.expenses, *a.sold, 0) < 0:
        sys.exit("Erro: o preço precisa ser maior que zero, e nada pode ser negativo.")
    if ruim := [n for n in ("discount", "refunds", "store", "share", "tax") if not 0 <= getattr(a, n) < 100]:
        sys.exit(f"Erro: de 0 a 99 em {', '.join('--' + n for n in ruim)}.")
    m = a.currency
    passos, sobra = por_copia(a)
    print("De cada cópia:")
    for nome, v in passos:
        print(f"  {nome}: {dinheiro(v, m)}")
    horas = a.hours * a.rate
    total = a.expenses + horas
    print(f"\nCusto: {dinheiro(a.expenses, m)} do bolso" + (f", mais {dinheiro(horas, m)} de {a.hours:g} horas: {dinheiro(total, m)}" if horas else f". As {a.hours:g} horas não têm valor: use --rate para ver a conta inteira"))
    print(f"Pagam o bolso: {math.ceil(a.expenses / sobra - 1e-9)} cópias." + (f" Pagam também as horas: {math.ceil(total / sobra - 1e-9)}." if horas else ""))
    print("\nSe vender:")
    for n in a.sold:
        ganho = n * sobra - a.expenses
        por_hora = f", {dinheiro(ganho / a.hours, m)} por hora trabalhada" if a.hours else ""
        print(f"  {n} cópias: {dinheiro(ganho, m)} depois das despesas{por_hora}")
    print("\nPalpites que mais mudam o resultado: desconto médio, imposto e horas. Quantas cópias jogos parecidos vendem: gd-validate-idea.")


if __name__ == "__main__":
    main()
