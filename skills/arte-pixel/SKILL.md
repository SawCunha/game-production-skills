---
name: arte-pixel
description: Desenha sprites em pixel art para jogo, da silhueta ao sombreado, com tamanho, paleta, grupos de pixels, contorno e revisão, no Pixelorama ou LibreSprite. Use quando falarem em pixel art, sprite, 16x16, 32x32, 8 bits, retrô, dithering, "meu sprite parece borrado" ou personagem em pixels. Não use para animar (arte-animacao-2d), tiles e fundo (arte-cenario-2d), pintura ou vetor (arte-pintura-2d).
---

# Pixel art

**Objetivo único:** um sprite legível no tamanho real, em que cada pixel foi decidido.

## Antes de desenhar, pesquise

1. **Como funciona:** `docs/design/arte.md` diz tamanho, paleta, contorno e luz. Sem ele, use `arte-direcao-2d`.
2. **Como é aplicado:** 3 sprites do **mesmo tamanho** de jogos bons, ampliados. Conte as cores.
3. **O que se espera:** referência real do que vai desenhar. Um machado de memória sai errado.

## Quantos pixels para quê

| Tamanho | Cabe | Não tente |
|---|---|---|
| 8×8 | Item, ícone, projétil | Rosto |
| 16×16 | Corpo e um traço marcante (chapéu, capa) | Dedos, boca |
| 32×32 | Olhos, roupa, arma | Expressão sutil |
| 64×64 | Expressão, dobra de pano | Fazer dez deles animados sozinho |

Exagere: cabeça grande, mão grande, arma grande. Proporção real some.

## Passos

1. **Silhueta** em uma cor só. Leia em tamanho real. Não reconheceu? Pare aqui e refaça: detalhe não salva.
2. **Cores chapadas** por área: pele, roupa, metal. Duas a quatro.
3. **Sombra e luz**, uma de cada por material, na direção do guia. Não contorne a forma com sombra por igual ("travesseiro"): escolha o lado.
4. **Desvio de matiz:** sombra puxa para o frio, luz para o quente. Só escurecer deixa sujo.
5. **Contorno** conforme o guia. Quebre-o onde a luz bate, se o estilo permitir.
6. **Limpeza:**
   - pixel solto sem função sai;
   - linha curva cresce e diminui em ordem (1, 2, 3, 2, 1), sem dente;
   - cantos duplos em linha fina saem.
7. **Suavização à mão**, só dentro do sprite e pouca. **Nunca** na borda externa: vira sujeira em outro fundo.
8. **Teste** em cima do cenário claro e do escuro, a 1×.

## No programa

- Pincel de 1 pixel, sem suavização. Ampliação sempre inteira.
- Uma camada por parte que vai se mexer: corpo, braço de trás, braço da frente, arma.
- Paleta travada, carregada do arquivo do projeto.
- Exporte sem redimensionar. Se o jogo pede maior, quem amplia é a engine.

## Quando o Claude desenha

Escreva o sprite como **grade de texto**, um caractere por pixel, e gere o PNG a partir dela. Assim dá para ver a silhueta antes de pintar e corrigir linha por linha. Vá até 32×32. Amplie 8 vezes com vizinho mais próximo, **olhe a imagem** e corrija. Repita pelo menos duas vezes. Diga ao usuário o que ficou fraco.

## Conferir

```bash
uv run ../arte-importar-2d/scripts/folha.py conferir sprites/heroi*.png --pixel --cores 32
```

- [ ] Reconhecível em preto, a 1×
- [ ] Nenhum pixel meio transparente
- [ ] Só cores da paleta
- [ ] Mesma luz e contorno dos outros

## Armadilhas

- **Reduzir uma pintura** e chamar de pixel art. O borrão não sai: redesenhe por cima.
- **Girar ou escalar** em ângulo quebrado. Redesenhe o quadro.
- **Dithering por hábito.** Em sprite pequeno que se mexe, ele pisca.

## Skills para usar junto

`draw`, `shade`, `palette` e `review` (Pixelorama; a pasta `rules` delas tem mais de 60 guias curtos por assunto: mãos, cabelo, água, metal). Leia só o guia do que vai desenhar.
