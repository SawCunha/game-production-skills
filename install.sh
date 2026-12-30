#!/bin/sh
# Instala uv, Python e o conjunto de skills de jogo em um projeto. Linux e macOS.
#   Dentro da pasta do jogo, sem baixar nada antes:
#     curl -fsSL https://github.com/SawCunha/game-production-skills/releases/latest/download/install.sh | sh
#   Repositório privado, com o GitHub CLI e login feito:
#     gh release download --repo SawCunha/game-production-skills --pattern install.sh --output - | sh
#   Com opções:   ... | sh -s -- --engine unity
#   Com o arquivo já baixado:   sh install.sh PASTA_DO_JOGO [opções]      sh install.sh --help
# Instala sempre a última versão publicada, mesmo rodando de um clone.
# SKILLS_JOGO_VERSAO escolhe outra publicada, como v1.2.0. Com 'local', usa os arquivos ao lado deste, para quem muda as skills.
set -eu

baixar() { # URL DESTINO
  if command -v curl >/dev/null 2>&1; then curl -fsSL "$1" -o "$2"
  elif command -v wget >/dev/null 2>&1; then wget -qO "$2" "$1"
  else echo "Erro: instale curl ou wget e rode de novo." >&2; return 1; fi
}

# O pacote de uma versão publicada. Sem acesso aberto (repositório privado), usa o login do GitHub CLI.
baixar_versao() { # VERSAO DESTINO
  repo=SawCunha/game-production-skills
  if [ -n "$1" ]; then url=https://github.com/$repo/releases/download/$1/skills-jogo.tar.gz
  else url=https://github.com/$repo/releases/latest/download/skills-jogo.tar.gz; fi
  baixar "$url" "$2" 2>/dev/null && return 0
  if command -v gh >/dev/null 2>&1; then
    # shellcheck disable=SC2086  # sem versão, o argumento some e o gh pega a última
    gh release download ${1:-} --repo "$repo" --pattern skills-jogo.tar.gz --output "$2" --clobber && return 0
  fi
  echo "Erro: não consegui baixar a versão ${1:-mais nova}. Confira a internet e se ela foi publicada:" >&2
  echo "  https://github.com/$repo/releases" >&2
  echo "Se o repositório for privado, instale o GitHub CLI (https://cli.github.com), rode 'gh auth login' e tente de novo." >&2
  return 1
}

# Tudo em uma função: se o download do script cair no meio, nada roda pela metade.
principal() {
  tmp=$(mktemp -d "${TMPDIR:-/tmp}/skills-jogo.XXXXXX")
  trap 'rm -rf "${tmp:?}"' EXIT
  trap 'exit 130' INT TERM

  versao=${SKILLS_JOGO_VERSAO:-}
  if [ "$versao" = local ]; then
    aqui=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
    [ -f "$aqui/install.py" ] || { echo "Erro: SKILLS_JOGO_VERSAO=local precisa do install.py ao lado deste arquivo." >&2; exit 1; }
    echo "Usando os arquivos de $aqui, não a versão publicada"
  else
    case "$versao" in ''|v[0-9]*.[0-9]*.[0-9]*) ;; *) echo "Erro: SKILLS_JOGO_VERSAO precisa ser uma versão publicada, como v1.2.0." >&2; exit 1 ;; esac
    echo "Baixando o conjunto (${versao:-última versão publicada})"
    if [ -n "${SKILLS_JOGO_PACOTE:-}" ]; then
      baixar "$SKILLS_JOGO_PACOTE" "$tmp/conjunto.tar.gz" || { echo "Erro: não consegui baixar $SKILLS_JOGO_PACOTE." >&2; exit 1; }
    else baixar_versao "$versao" "$tmp/conjunto.tar.gz" || exit 1; fi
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
