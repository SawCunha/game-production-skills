#!/bin/sh
# Instala uv, Python e o conjunto de skills de jogo em um projeto. Linux e macOS.
#   sh instalar.sh PASTA_DO_JOGO [opções]      sh instalar.sh --help
set -eu
aqui=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)

if ! command -v uv >/dev/null 2>&1; then
  PATH="$HOME/.local/bin:$PATH"; export PATH
fi
if ! command -v uv >/dev/null 2>&1; then
  echo "Instalando o uv (instalador oficial: https://astral.sh/uv/install.sh)"
  tmp=$(mktemp)
  trap 'rm -f "$tmp"' EXIT
  if command -v curl >/dev/null 2>&1; then curl -LsSf https://astral.sh/uv/install.sh -o "$tmp"
  elif command -v wget >/dev/null 2>&1; then wget -qO "$tmp" https://astral.sh/uv/install.sh
  else echo "Erro: instale curl ou wget e rode de novo." >&2; exit 1; fi
  sh "$tmp"
  rm -f "$tmp"
  command -v uv >/dev/null 2>&1 || { echo "Erro: o uv não apareceu. Abra um terminal novo e rode de novo." >&2; exit 1; }
fi
echo "uv: $(uv --version)"

if ! uv python find '>=3.11' >/dev/null 2>&1; then
  echo "Instalando o Python 3.13 pelo uv"
  uv python install 3.13
fi
exec uv run --no-project --python '>=3.11' "$aqui/instalar.py" "$@"
