---
name: gd-balanceamento
description: Balanceia itens, armas, torres, cartas, unidades e classes de um jogo com curva de custo, comparação de opções, counters e um script que acha opções fortes, fracas e dominadas. Use quando falarem em balancear, overpowered, nerf, buff, dano por segundo, custo-benefício, "ninguém usa esse item" ou "todo mundo usa o mesmo". Não use para fluxo de moeda no tempo (gd-economia) nem para curva de desafio das fases (gd-dificuldade).
---

# Balanceamento

**Objetivo único:** fazer cada opção valer o que custa e ter um momento em que é a escolha certa. Opções iguais também são um erro: aí não há escolha.

## Antes de escrever, pesquise

Leia `references/pesquisa.md` e procure:

1. **Como funciona:** como o gênero mede valor (dano por segundo por ouro, vida efetiva, alcance)?
2. **Como é aplicado:** notas de atualização de um jogo vizinho: o que mudaram, quanto e por quê?
3. **O que se espera:** variedade de escolhas medida como? Defina a meta antes de mexer.

## Passos

1. **Diga que tipo de equilíbrio é:**
   - *Transitivo*: o melhor custa mais. Resolve-se com curva de custo.
   - *Intransitivo*: pedra, papel e tesoura. Resolve-se com matriz de confrontos.
   - *Situacional*: vale conforme mapa, onda ou combinação. Resolve-se com cenários.
   A maioria dos jogos mistura os três, e a curva de custo sozinha não vê os dois últimos.
2. **Escolha uma âncora:** a opção mais simples, que você declara justa. Tudo é medido contra ela.
3. **Ponha os dados em CSV**, uma linha por opção, com unidades no cabeçalho. Número dentro do código não se balanceia.
4. **Calcule o valor** com pesos escritos e justificados e rode:

   ```bash
   uv run scripts/curva_custo.py torres.csv --custo custo --peso dps=1 --peso alcance_m=4
   ```

   Ele ajusta a curva, mostra o desvio de cada opção e lista as dominadas (custam igual ou mais e não ganham em nada).
5. **Leia os desvios como perguntas.** Uma torre que congela aparece "fraca" porque o peso não vê o congelamento. Dê um valor ao efeito ou marque como situacional com `--fora Gelo`, para ela não entortar a curva das outras. Não aumente o dano por reflexo.
   Suspeita de uma opção quebrada? Rode de novo com `--fora` nela: o script diz quanto ela custaria pela curva das outras.
6. **Monte a matriz de confrontos** quando houver tipos. Cada linha precisa de uma vitória e de uma derrota.
7. **Mude uma coisa por vez**, com motivo e previsão: "custo de 100 para 120; espero que o uso caia de 80% para perto de 50%".
8. **Teste e compare com a previsão.** Se errou a direção, o modelo está errado, não só o número.

## Entrega: `docs/design/balanceamento.md` e os CSV

```markdown
# Balanceamento: [grupo]
Âncora: ___ | Pesos e motivo: ___
## Resultado
| Opção | Custo | Valor | Desvio | Papel (quando é a certa) | Ação |
## Matriz de confrontos
## Mudanças
| Data | O quê | De → para | Previsão | O que aconteceu |
```

A coluna "Papel" é a mais importante. Opção sem papel deve ser redesenhada ou cortada, não ajustada.

## Quanto mexer

Com desvio grande, mexa bastante: dobrar ou cortar pela metade mostra logo a direção. Refine com passos menores depois. Passos de 2% no começo gastam testes sem ensinar nada.

## Conferir

- Nenhuma opção dominada sem motivo escrito.
- Os números do documento são iguais aos do CSV e aos do jogo.
- Você tentou quebrar: qual combinação ganha sempre?
- O que ainda depende de playtest está marcado assim.

## Armadilhas

- **Só enfraquecer.** Se uma opção é divertida e forte, tente primeiro levantar as outras.
- **Média que esconde.** 50% de uso pode ser 0% entre iniciantes e 100% entre veteranos.
- **Contador um para um.** "Só X vence Y" vira chave e fechadura. Prefira respostas que servem a vários problemas em graus diferentes.

## Depois

`gd-economia` para o ritmo de ganho. Dados no editor: parceira `unity-scriptableobjects` ou `unreal-editor-dados`.
