# Comandos por programa

## Conteúdo
- AniCraft
- PhotoCraft
- Krita
- Pixelorama
- Fontes

## AniCraft

Conferido rodando em Linux, compilado do código em 28/12/2026 (precisa de Rust; cerca de 10 minutos em máquina simples).

```bash
git clone --depth 1 https://github.com/storytold/anicraft && cd anicraft
cargo build --release --locked -p anicraft-cli      # sai em target/release/anicraft-cli

anicraft-cli commands > comandos.json               # todos os comandos e parâmetros
anicraft-cli formats                                # formatos de exportação
```

Uma moeda girando, do zero à folha:

```bash
anicraft-cli new --out moeda.anicraft --width 64 --height 64 --fps 12
anicraft-cli run moeda.anicraft assets/moeda-roteiro.json --save moeda.anicraft --in-place
anicraft-cli export moeda.anicraft --format sprite-sheet --out moeda.png --from 1 --to 8 --options '{"columns": 8, "padding": 2}'
```

O roteiro é uma lista de `{"cmd": "...", "params": {...}}`. Copie o exemplo e troque as formas.

- `sprite-sheet` grava também `moeda.json`, com a posição e o tempo de cada quadro. Se já houver um arquivo com esse nome, ele recusa: não dê ao roteiro o nome da folha.
- A folha sai com fundo **transparente**. O `render-seq` pinta o fundo do palco: não serve para sprite.
- `--from` e `--to` contam a partir de 1. Dentro do JSON, os quadros contam a partir de **0**.
- A folha tem limite de 16.777.216 pixels. Faça o palco do tamanho do sprite, não da tela.
- O desenho é vetorial e suavizado: não serve para pixel art.
- Crie a peça, transforme em símbolo (`modify.convert_to_symbol`), e anime a posição, a escala e a rotação do símbolo.

Confira a sintaxe exata com `--help`: o programa está em alfa e muda.

## PhotoCraft

```bash
photocraft-cli --help
photocraft-cli batch --actions acoes.json --in ./bruto --out ./pronto
photocraft-cli mcp --headless --automation-read-root ./arte --automation-write-root ./arte
```

No AppImage: `./photocraft-VERSAO-linux-x86_64.AppImage --cli --help`. Abre `.kra` com camadas, só para leitura: salve em `.ora`. Não testado por nós.

## Krita

```bash
krita peca.kra --export --export-filename peca.png
krita --export-sequence --export-filename quadro.png animacao.kra
```

## Pixelorama

```bash
Pixelorama.x86_64 --headless --quit -- --help
Pixelorama.x86_64 --headless --quit -- arquivo.pxo --export --spritesheet
```

As opções de sistema vêm antes do `--`, as do programa depois. Abre `.aseprite`, `.kra`, `.psd` e `.ora`. Rode com `--help` para ver as opções da sua versão. Não testado por nós.

## Fontes
- https://getartcraft.com/apps e https://github.com/storytold
- https://github.com/storytold/anicraft/blob/main/docs/mcp.md
- https://docs.krita.org/en/reference_manual/linux_command_line.html
- https://pixelorama.org/user_manual/cli/ e https://pixelorama.org/user_manual/Import/
- MCP da comunidade para Pixelorama: https://github.com/abidoo22/Pixelorama-MCP
- "Maduro ou alfa" segue o que cada página declara. O que o Claude faz bem ou mal é a nossa avaliação.
