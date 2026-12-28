---
name: arte-pintura-2d
description: Cria arte 2D em alta resolução para jogo, pintada à mão ou em vetor, com personagem em camadas pronto para animar, no Krita, PhotoCraft, Inkscape ou VectorCraft. Use quando falarem em arte desenhada, ilustração, vetor, cartoon, pintura digital, personagem em partes, PSD em camadas ou arte de capa. Não use para pixel art (arte-pixel), animar (arte-animacao-2d) nem cenário e tiles (arte-cenario-2d).
---

# Arte pintada e vetorial

**Objetivo único:** uma peça limpa, no estilo do guia, com camadas que servem ao jogo.

## Antes de desenhar, pesquise

1. **Como funciona:** `docs/design/arte.md`, e onde a peça aparece: tamanho máximo na tela, em pixels.
2. **Como é aplicado:** 3 peças do estilo, vistas de perto. A linha varia de espessura? Quantos tons por material?
3. **O que se espera:** fica parada ou vai se mexer? Muda tudo nas camadas.

## Pintura ou vetor

| | Pintura (Krita) | Vetor (Inkscape, VectorCraft) |
|---|---|---|
| Bom para | Clima, textura, personagem expressivo | Forma simples, humor, ícone, variação de cor |
| Muda de tamanho | Perde qualidade | Livre |
| O Claude ajuda | Preparando, organizando, exportando | Desenhando de verdade |

## Tamanho

Trabalhe em **2 vezes** o maior tamanho em tela e exporte reduzido. Personagem que ocupa 400 pixels de altura em 1080p: desenhe com 800 e pense em 4K antes de exportar.

## Passos

1. **Miniaturas:** seis silhuetas de 2 cm. Escolha uma. É a hora barata de errar.
2. **Rascunho** com linha de ação e volumes simples.
3. **Vire na horizontal.** O erro de proporção aparece.
4. **Linha** em camada própria, mais grossa no contorno e no lado da sombra.
5. **Cor chapada** em camada fechada por parte. Só cores da paleta.
6. **Sombra** em camada que multiplica, presa à cor; **luz** por cima. Dois tons resolvem quase tudo.
7. **Tire detalhe** até quase faltar. Detalhe demais vira ruído em movimento.
8. **Exporte** PNG com transparência e confira a borda em fundo claro e escuro.

## Personagem que vai se mexer por peças

Desenhe para os ossos:

- Uma camada por parte: cabeça, tronco, braço (cima, baixo, mão), perna (cima, baixo, pé), cabelo, pano.
- **Pinte por baixo da emenda:** cada parte continua redonda para dentro da vizinha, senão o cotovelo abre um buraco.
- Pose neutra, braços afastados do corpo, sem sobreposição de sombra entre partes.
- Olhos e bocas como peças trocáveis.
- Nomes iguais em todos os personagens: `braco_cima_E`. O mesmo esqueleto serve para vários.
- Entregue em **PSD ou PSB** para o PSD Importer da Unity. O Krita salva PSD: reabra e confira camadas e modos de mistura, porque nem tudo passa.

## Quando o Claude desenha

Vetor escrito em SVG, com formas simples: até uns 30 caminhos por peça. Renderize, **olhe**, corrija proporção primeiro e curva depois. Para personagem expressivo, entregue silhueta, paleta e camadas nomeadas para o usuário desenhar por cima.

Se o usuário tiver a skill `desenho-anime` instalada, ela cobre anatomia, rosto e traço no Krita com muito mais profundidade. Use-a para desenhar e volte aqui para as camadas e a exportação.

## Conferir

- [ ] Reconhecível em silhueta e em cinza
- [ ] Sem franja clara na borda
- [ ] Camadas nomeadas, sem "Camada 37"
- [ ] Original salvo em `arte/`, com o exportado separado
- [ ] Peças giradas em 45° não abrem buraco

## Armadilhas

- **Terminar um personagem lindo antes de testar o estilo no jogo.**
- **Efeito de camada** que só existe naquele programa. Achate uma cópia antes de exportar.
