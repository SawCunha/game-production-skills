---
name: arte-importar-2d
description: Confere, junta em folha e importa arte 2D na Unity e na Unreal sem borrão, linha entre tiles, tremor ou tamanho errado, com script que acha defeito no PNG. Use quando falarem em importar sprite, spritesheet, atlas, pixels por unidade, sprite borrado, linha entre tiles, sprite tremendo, Paper2D, Aseprite na Unity ou PSD Importer. Não use para desenhar (arte-pixel, arte-pintura-2d) nem para montar a fase (gd-fases-2d).
---

# Importar arte 2D

**Objetivo único:** a arte aparece no jogo igual ao que foi desenhado.

## Antes de importar, pesquise

1. **Como funciona:** `docs/design/arte.md` diz resolução, pixels por unidade e estilo.
2. **Como é aplicado:** já há sprite certo no projeto? Copie a configuração dele.
3. **O que se espera:** quantas peças vão entrar? Mais de dez pede configuração automática.

## 1. Conferir o arquivo

```bash
uv run scripts/folha.py conferir arte/export/*.png --pixel --cores 32
```

| Aponta | Por quê |
|---|---|
| Tamanhos diferentes na mesma animação | O personagem treme |
| Pixel meio transparente em pixel art | Sujeira na borda |
| Cores demais | Fugiu da paleta, ou foi redimensionado |
| Sem transparência | Fundo branco no jogo |
| Desenho encostado na borda | Corta ou vaza no atlas |
| Nome com espaço, acento ou maiúscula | Quebra em outro sistema |

## 2. Juntar em folha, se precisar

```bash
uv run scripts/folha.py montar quadros/moeda_*.png --saida moeda.png --colunas 8 --ms 80
```

Grava a imagem e um `.json` com posição e tempo de cada quadro. Na Unity, deixar os quadros soltos e usar **Sprite Atlas** dá menos trabalho.

## 3. Unity

| Ajuste | Pixel art | Arte em alta |
|---|---|---|
| Texture Type | Sprite (2D and UI) | Idem |
| Pixels Per Unit | O do guia, igual em tudo | Idem |
| Filter Mode | **Point** | Bilinear |
| Compression | **None** | Normal ou High Quality |
| Mip Maps | Desligado | Desligado, salvo zoom grande |
| Pivot | Pés do personagem | Idem |

- **Preset:** acerte um, salve como Preset e registre no *Preset Manager* para a pasta. Os próximos entram certos.
- **Pixel Perfect Camera** com a resolução do guia. A oficial tem o guia `configure-2d-pixel-perfect`.
- **Sprite Atlas** com espaço de 4 pixels entre peças.
- **`.aseprite` direto:** pacote *2D Aseprite Importer*, com as animações pelas etiquetas. Pixelorama 1.2.2 ou mais novo salva nesse formato.
- **PSD em camadas:** *2D PSD Importer*, com *Mosaic* e *Character Rig* para ossos.
- **Mapa:** o do LDtk entra pelo LDtkToUnity; o do Tiled, pelo SuperTiled2Unity. Os dois são da comunidade.

## 4. Unreal

1. Ligue o plugin **Paper 2D**.
2. Importe e, com o botão direito na textura: *Sprite Actions > Apply Paper 2D Texture Settings*. Tira o borrão.
3. *Extract Sprites* corta a folha. Escolha o nome antes de extrair: o Flipbook depende da ordem.
4. *Pixels per unit* igual em tudo, em *Project Settings > Paper2D - Import*.
5. Selecione os sprites, botão direito, *Create Flipbook*.
6. O mapa do Tiled entra salvo como `.json`.

**Sinceridade:** a Unreal faz 2D, mas o Paper 2D recebe pouca atenção há anos. Para jogo só 2D, a Unity poupa tempo. Escolha a Unreal quando houver 3D ou luz que justifique.

## Defeitos comuns

| Defeito | Causa provável |
|---|---|
| Borrado | Filtro bilinear, compressão, ou escala que não é inteira |
| Linha entre tiles | Sem espaço no atlas, câmera em posição quebrada, suavização ligada |
| Treme ao andar | Posição quebrada, quadros de tamanhos diferentes, pivot variando |
| Pixels de tamanhos diferentes | Pixels por unidade ou escala diferente entre peças |
| Franja branca | Exportado sem cor na borda transparente. Exporte sem fundo branco por baixo |
| Cor lavada | sRGB desligado, ou perfil de cor no PNG |

## Conferir

- [ ] Comparação lado a lado com o original, a 1× e 4×
- [ ] Em movimento, com a câmera andando devagar
- [ ] Em 1080p, 1440p e 1280×800
- [ ] Poucos atlas por cena

## Skills para usar junto

`configure-2d-pixel-perfect`, `create-tile-palette-or-rule-tiles`, `unity-tilemap-2d`, `unity-2d-animation`.

Fontes em `references/pesquisa.md`.
