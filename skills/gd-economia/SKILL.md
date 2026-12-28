---
name: gd-economia
description: Projeta a economia interna de um jogo, com fontes, drenos, conversões, estoque e realimentação, e simula o saldo ao longo do tempo com um script. Use quando falarem em moeda, ouro, recursos, sucata, energia, loja, crafting, inflação, grind, "sobra dinheiro", "falta recurso" ou diagrama Machinations. Não use para o preço justo de cada item (gd-balanceamento) nem para monetização com dinheiro real.
---

# Economia do jogo

**Objetivo único:** controlar de onde os recursos vêm, para onde vão e quanto o jogador tem em cada momento, para que gastar seja uma decisão.

## Antes de escrever, pesquise

Leia `loop.md` e `references/pesquisa.md`. Procure:

1. **Como funciona:** quantas moedas um jogo vizinho usa e qual decisão cada uma cria?
2. **Como é aplicado:** quanto se ganha e se gasta por minuto ou por fase nele (guias e wikis costumam ter)?
3. **O que se espera:** que sensação o saldo deve dar em cada fase: aperto, alívio, fartura?

## Passos

1. **Liste os recursos** e a decisão que cada um cria. Recurso sem decisão própria deve ser fundido com outro.
2. **Desenhe o fluxo:** fontes (criam), drenos (destroem), conversores (trocam um por outro), estoques (guardam, com ou sem teto).
3. **Marque a realimentação.** Positiva: ter mais faz ganhar mais. Negativa: ter mais custa mais. Para cada laço, escreva se é proposital.
4. **Procure o beco sem saída.** Existe estado em que o jogador não ganha nem gasta? É o pior defeito de economia. Garanta uma fonte mínima ou uma saída.
5. **Defina a curva-alvo do saldo** por passo (onda, dia, fase): "na onda 5, dá para comprar uma coisa das três que quero".
6. **Simule** antes de implementar:

   ```bash
   uv run scripts/simular_economia.py assets/exemplo.json --passos 20
   ```

   Copie `assets/exemplo.json` e troque pelos números do jogo. Rode com o jogador médio, o ruim (ganha menos) e o ótimo.
7. **Ajuste o dreno antes da fonte.** Cortar ganho dói e parece punição. Dar um bom motivo para gastar resolve a sobra e cria escolha.

## Entrega: `docs/design/economia.md` e o JSON da simulação

```markdown
# Economia
## Recursos
| Recurso | Decisão que cria | Teto | Saldo-alvo no início, meio e fim |
## Fluxo
| Tipo | Nome | Recurso | Quantidade | Quando |
## Realimentação
| Laço | Positiva ou negativa | Proposital? | Freio |
## Simulação
Perfis testados, resultado e o que mudou
```

Se houver diagrama, desenhe com setas de fonte para dreno.

## Diagnóstico

| Sintoma | Causa provável | Tente |
|---|---|---|
| Sobra recurso no fim | Drenos param de crescer | Dreno opcional que escala com o progresso |
| Quem perde um pouco perde tudo | Laço positivo sem freio | Reembolso parcial, renda mínima |
| Líder nunca é alcançado | Laço positivo forte | Custo crescente |
| Partida não acaba | Laço negativo forte | Encerramento forçado, pressão crescente |
| Ninguém gasta | Medo de precisar depois | Mostrar o que vem, permitir devolução |

## Economias dos dois lados

Se a IA também tem recursos, simule os dois lados no mesmo arquivo e use `--ganho-em` com os recursos do jogador, para o perfil ruim não enfraquecer a IA junto. Verifique o laço cruzado: quando um destrói algo do outro e ganha com isso, o efeito vale em dobro (um sobe e o outro desce). É fácil virar bola de neve.

## Conferir

- Nenhum recurso fica negativo e nenhum trava a partida na simulação.
- O perfil ruim ainda consegue agir. O ótimo ainda tem o que querer.
- Os números do documento são os do JSON.

## Armadilhas

- **Moeda nova para tapar buraco.** Cada moeda cobra atenção do jogador para sempre.
- **Simulação como verdade.** Ela mostra erro de conta e tendência. Quem gasta mal de propósito só aparece no `gd-playtest`.

## Depois

`gd-balanceamento` para preços e `gd-dificuldade` para casar saldo e desafio.
