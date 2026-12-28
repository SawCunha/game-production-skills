---
name: arte-ferramentas-2d
description: Escolhe, instala e opera programas grátis de arte 2D para jogo, com a suíte do ArtCraft (PhotoCraft, VectorCraft, AniCraft), Krita, Pixelorama, LibreSprite, Inkscape, Tiled e LDtk, inclusive por linha de comando e MCP. Use quando falarem em ArtCraft, Craft Apps, qual programa usar para sprite, instalar programa de desenho, exportar em lote ou ligar o Claude ao programa de arte. Não use para as regras visuais (arte-direcao-2d) nem para importar na engine (arte-importar-2d).
---

# Ferramentas de arte 2D

**Objetivo único:** o programa grátis certo, instalado, e o Claude capaz de operá-lo quando dá.

## Antes de escolher, pesquise

A lista tem data: 28/12/2026. Os Craft Apps mudam toda semana. Confira versão e licença na página oficial.

## "ArtCraft" são duas coisas

- **Craft Apps**: programas de verdade, abertos e grátis (MIT ou Apache-2.0), para Windows, macOS, Linux e quase todos também no navegador. **São estes que usamos.**
- **ArtCraft**, o aplicativo principal: cria imagem e vídeo com IA. Não use sem o usuário pedir, porque muda a direção de arte e a declaração na loja.

## Escolha

| Preciso de | Primeiro | Alternativa |
|---|---|---|
| Pixel art e animação quadro a quadro | **Pixelorama** | LibreSprite |
| Pintura, cenário, arte à mão | **Krita** | PhotoCraft |
| Ajustar, recortar e compor camadas, abrir PSD | **PhotoCraft** | Krita, GIMP |
| Vetor: ícone, logotipo, peça que muda de tamanho | **Inkscape** | VectorCraft |
| Animação por peças e interpolação | **AniCraft** | A própria Unity, com ossos |
| Montar mapa de tiles | **LDtk** | Tiled |
| Textura que se repete, por nós | Material Maker | MaterialCraft |

**Maduro ou alfa?** Krita, Inkscape, Pixelorama, LibreSprite, Tiled e LDtk são estáveis. Os Craft Apps se declaram em alfa ou em desenvolvimento: ótimos para operar por comando, mas guarde sempre uma cópia em formato aberto (PNG, SVG, ORA) e não deixe o único original de meses em um deles.

Dois programas bastam para um jogo pequeno: um de desenho e um de mapa.

## Instalar

| Programa | Linux | Windows e macOS |
|---|---|---|
| Craft Apps | Flatpak, `.deb` ou AppImage em https://getartcraft.com/apps, ou o **ArtCraft Launcher**, que instala e atualiza todos | Mesma página |
| Krita | Flatpak ou AppImage em https://krita.org | Mesma página |
| Pixelorama | https://pixelorama.org, itch.io ou Flatpak | Mesma página |
| Inkscape, Tiled | Gerenciador do sistema ou Flatpak | Página oficial |
| LDtk | https://ldtk.io | Mesma página |

Peça o sim antes de instalar.

## Por linha de comando

O que o Claude consegue fazer sem abrir janela. Detalhes e exemplos em `references/comandos.md`:

| Programa | Consegue |
|---|---|
| **AniCraft** (`anicraft-cli`) | Desenhar, animar e exportar folha de sprites com JSON. Testado neste conjunto |
| **PhotoCraft** (`photocraft-cli`) | Converter, processar em lote, abrir `.kra` e `.psd` |
| **VectorCraft** (`vectorcraft-cli`) | Editar e exportar vetor |
| **Krita** | Exportar `.kra` para PNG e sequência de quadros |
| **Pixelorama** | Exportar folha e GIF sem janela |

## Ligar ao Claude por MCP

Os Craft Apps trazem servidor MCP. Com pastas travadas, ele só lê e só escreve onde você disser:

```bash
claude mcp add anicraft -- /caminho/anicraft-cli mcp --headless \
  --automation-read-root "$PWD/arte" --automation-write-root "$PWD/arte"
```

Para trabalhar na janela aberta, ligue nas preferências do programa a opção que deixa agentes usarem a janela. Pixelorama tem um MCP da **comunidade**, que consegue rodar código dentro do programa: use em projeto com commit.

## Pastas

```
arte/                  originais editáveis (.pxo .kra .svg .anicraft .ldtk), no Git LFS
  personagens/ cenario/ interface/ efeitos/
Assets/Arte ou Content/Arte    só o exportado
```

Original **nunca** só na engine. Perdeu o editável, perdeu a peça.

## Conferir

- O programa abriu, salvou e exportou um PNG com fundo transparente.
- O PNG passou no `folha.py` da `arte-importar-2d`.
- Os originais estão no controle de versão.

## O que o Claude faz bem e o que não faz

Bem: peça geométrica, ícone, tile, paleta, variação de cor, montagem, exportação, conferência, animação por peças. Mal: rosto expressivo, mão, pose viva, pintura com clima. Nessas, ele prepara tamanho, paleta, guia e camadas, e **você desenha**. Sempre abra a imagem antes de dizer que ficou pronta.
