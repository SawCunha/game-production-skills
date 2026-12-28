# Pesquisa: balanceamento

## Como funciona
Ian Schreiber separa mecânicas **transitivas** (algo é melhor e por isso custa mais) de **intransitivas** (cada coisa vence alguma e perde de outra). Nas transitivas, põe-se tudo na mesma moeda e se busca benefício igual a custo: é a curva de custo.

A forma da curva decide o ritmo:

| Forma | Efeito |
|---|---|
| Reta | Barato e caro valem igual por ponto gasto |
| Benefício cresce mais rápido que o custo | O fim do jogo domina, e guardar compensa |
| Benefício cresce mais devagar | O começo domina, e muitos baratos ganham |

Para matrizes intransitivas, o ideal raramente é cada opção com a mesma frequência. Se vencer com pedra vale o dobro, as frequências de equilíbrio mudam.

## Como é aplicado
1. Lista em CSV, âncora, pesos.
2. Ajuste da curva e leitura dos desvios.
3. Simulação ou cenário para o que a curva não vê: área, lentidão, alcance, combinação.
4. Playtest e dados de uso.

Efeitos que a curva não vê e um jeito de estimar:

| Efeito | Estimativa inicial |
|---|---|
| Dano em área | dano × alvos médios atingidos (conte em vídeo) |
| Lentidão de 30% | tempo a mais no alcance = 1 / (1 − 0,30), ou 1,43 vez o dano de quem atira |
| Alcance | tempo do alvo dentro do alcance = trecho coberto / velocidade |
| Dano com excesso | dano útil = dano − o que passa da vida que faltava |

## O que se espera
- Opções próximas da curva e diferentes entre si.
- Mais de uma estratégia vencedora em playtest.
- Mudanças menores a cada rodada.

## Fontes
- Game Balance, Schreiber e Romero: https://www.routledge.com/Game-Balance/Schreiber-Romero/p/book/9781315156422
- Notas da aula sobre curva de custo: https://bowling-bash.blogspot.com/2011/03/literature-game-balance-ch3-transitive.html
- Curso de Cornell: https://www.cs.cornell.edu/courses/cs3152/2026sp/lectures/lecture6/slides-6.pdf
