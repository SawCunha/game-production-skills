# Pesquisa: economia interna

## Como funciona
O modelo Machinations descreve um jogo como fluxo de recursos entre poucos elementos, o que deixa visíveis os laços de realimentação que em planilha somem:

| Elemento | Faz | Exemplo |
|---|---|---|
| Fonte | cria | inimigo que solta sucata |
| Dreno | destrói | conserto |
| Conversor | troca | sucata vira torre |
| Troca | muda de dono | loja |
| Estoque | guarda | carteira com teto |

Fontes e drenos juntos definem o preço de fato de um recurso, seja qual for o número escrito na loja.

**Beco sem saída**: quando a fonte de A depende de B e a de B depende de A, e os dois chegam a zero, nada mais acontece.

**Realimentação**: positiva leva à bola de neve; negativa leva ao empate sem fim. O normal é usar positiva para dar crescimento e negativa para segurar o final.

## Como é aplicado
1. Tabela de fluxos por passo.
2. Simulação com 3 perfis de jogador.
3. Curva de saldo comparada com a curva-alvo.
4. Dado real de partida comparado com a simulação.

Reembolso ao perder algo funciona como freio na bola de neve: com 50% de devolução, perder uma torre de 100 custa 50 e deixa o jogador reagir.

## O que se espera
- O jogador diz "queria as duas coisas, mas só dava uma".
- O saldo encosta no zero às vezes, e nunca prende.
- O fim do jogo ainda tem uso para o recurso.

## Fontes
- Machinations (Dormans): https://cdn.aaai.org/ojs/12477/12477-52-16005-1-2-20201228.pdf
- Fontes, drenos e becos sem saída: https://cs.cornell.edu/courses/cs3152/2013sp/lectures/07-Balance.pdf
