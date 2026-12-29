#!/bin/sh
# Instala uv, Python e o conjunto de skills de jogo em um projeto. Linux e macOS.
#   Dentro da pasta do jogo, sem baixar nada antes:
#     curl -fsSL https://raw.githubusercontent.com/SawCunha/skills-jogo/main/install.sh | sh
#   Com opções:   ... | sh -s -- --engine unity
#   Do clone:     sh install.sh PASTA_DO_JOGO [opções]      sh install.sh --help
# SKILLS_JOGO_VERSAO escolhe outra versão, como v1.2.0, ou um ramo, como main (padrão: a última publicada).
set -eu

baixar() { # URL DESTINO
  if command -v curl >/dev/null 2>&1; then curl -fsSL "$1" -o "$2"
  elif command -v wget >/dev/null 2>&1; then wget -qO "$2" "$1"
  else echo "Erro: instale curl ou wget e rode de novo." >&2; return 1; fi
}

# Tudo em uma função: se o download do script cair no meio, nada roda pela metade.
principal() {
  aqui=
  case "$0" in *install.sh) aqui=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd) ;; esac
  tmp=$(mktemp -d "${TMPDIR:-/tmp}/skills-jogo.XXXXXX")
  trap 'rm -rf "${tmp:?}"' EXIT
  trap 'exit 130' INT TERM

  if [ -z "$aqui" ] || [ ! -f "$aqui/install.py" ]; then
    repo=https://github.com/SawCunha/skills-jogo
    versao=${SKILLS_JOGO_VERSAO:-}
    echo "Baixando o conjunto (${versao:-última versão})"
    if [ -n "${SKILLS_JOGO_PACOTE:-}" ]; then url=$SKILLS_JOGO_PACOTE
    elif [ -n "$versao" ]; then url=$repo/archive/$versao.tar.gz
    else url=$repo/releases/latest/download/skills-jogo.tar.gz; fi
    baixar "$url" "$tmp/conjunto.tar.gz" ||
      { echo "Erro: não consegui baixar $url. Confira a internet e a versão." >&2; exit 1; }
    mkdir "$tmp/conjunto"
    tar -xzf "$tmp/conjunto.tar.gz" -C "$tmp/conjunto" --strip-components=1
    aqui=$tmp/conjunto
  fi

  command -v uv >/dev/null 2>&1 || { PATH="$HOME/.local/bin:$PATH"; export PATH; }
  if ! command -v uv >/dev/null 2>&1; then
    echo "Instalando o uv (instalador oficial: https://astral.sh/uv/install.sh)"
    baixar https://astral.sh/uv/install.sh "$tmp/uv.sh"
    sh "$tmp/uv.sh" </dev/null
    command -v uv >/dev/null 2>&1 || { echo "Erro: o uv não apareceu. Abra um terminal novo e rode de novo." >&2; exit 1; }
  fi
  if ! uv python find '>=3.11' >/dev/null 2>&1; then
    echo "Instalando o Python 3.13 pelo uv"
    uv python install 3.13
  fi
  uv run --no-project --python '>=3.11' "$aqui/install.py" "$@"
}

principal "$@"
