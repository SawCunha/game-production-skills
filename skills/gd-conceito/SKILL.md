---
name: gd-conceito
description: Transforma uma ideia solta de jogo em um conceito de uma página, com a experiência desejada, o gancho, o público e de 3 a 5 pilares que ajudam a decidir. Use quando a ideia já estiver escolhida, ou quando falarem em pilares, high concept, pitch, fantasia do jogador ou "o que faz meu jogo ser único". Não use para pesquisar se já existe algo igual ou achar uma ideia (gd-ideia), detalhar mecânicas (gd-loop-mecanicas) nem prazos (gd-escopo-producao).
---

# Conceito e pilares

**Objetivo único:** deixar por escrito que experiência o jogo entrega, para quem, e quais pilares decidem o que entra. Sai uma página, não um documento de design inteiro.

## Antes de escrever, pesquise

Se existe `docs/design/ideia.md`, a pesquisa de parecidos já está feita: parta dela. Se não existe e a originalidade importa, faça a `gd-ideia` primeiro.

Leia `references/pesquisa.md` e procure na web o que muda com o tempo:

1. **Como funciona:** 3 a 5 jogos vizinhos da ideia. Qual é o verbo principal e o que as avaliações elogiam e criticam?
2. **Como é aplicado:** como esses jogos se apresentam em uma frase na loja?
3. **O que se espera:** que emoção os jogadores relatam? É a que o usuário quer?

Se o usuário disser que a ideia precisa ser inédita, procure de verdade antes de afirmar. Escreva "não achei nada igual em X buscas", nunca "ninguém fez".

## Passos

1. **Comece pela emoção.** O jogador recebe o jogo na ordem inversa de quem cria: primeiro sente, depois entende as regras. Escolha 1 ou 2 estéticas principais do MDA (lista na referência) no lugar de "divertido", que não ajuda a decidir nada.
2. **Escreva a fantasia:** "Você é ___ que precisa ___, mas ___." O "mas" é onde mora o conflito. Se ele não existir, ainda é um tema, não um jogo.
3. **Ache o gancho:** o que a pessoa contaria a um amigo em 10 segundos. Prefira gancho que apareça jogando, não só na história.
4. **Escreva de 3 a 5 pilares.** Cada um é uma afirmação que corta alguma coisa. Teste: diga uma ideia boa que este pilar faz você recusar. Se não cortar nada, reescreva.
5. **Defina o público pelo comportamento:** "joga 10 minutos no ônibus" ajuda mais do que "homens de 18 a 35".
6. **Liste o que o jogo não é.** Três itens evitam meses de discussão.
7. **Ache a dúvida mortal:** a frase que, se for falsa, derruba o jogo. Ela vira a hipótese do protótipo.

## Entrega: `docs/design/conceito.md`

Na trilha rápida da `jogo-maestro`, escreva só o essencial nas primeiras seções de `docs/design/jogo.md`, sem criar este arquivo.

```markdown
# [Nome provisório]
**Uma frase:**
**Fantasia:** Você é ___ que precisa ___, mas ___.
**Experiência principal:** [1 ou 2 estéticas, com o que o jogador sente e quando]
**Gancho:**
**Público:** [comportamento, plataforma, duração da sessão]

## Pilares
1. **[Afirmação]**. Por isso não teremos: ___

## O que não é
## Vizinhos
| Jogo | O que pegamos | Em que somos diferentes |
## Dúvida mortal
Se ___ for falso, o jogo não funciona. Testamos com ___.
```

### Exemplo de pilar

- Fraco: "Combate divertido e estratégico". Todo jogo diria isso.
- Forte: "O jogador prepara, depois assiste". Por isso não teremos: controle direto das unidades durante a onda.

## Comparar ideias

Monte uma tabela com gancho em 10 s, dúvida mortal, custo do protótipo em dias e risco maior. Recomende uma e diga por quê. Não some notas: um 9 em gancho não compensa uma ideia que não cabe na equipe.

## Conferir antes de entregar

- Cada pilar recusa pelo menos uma ideia boa.
- A frase única faz sentido sem citar outro jogo.
- A dúvida mortal pode ser testada em dias, sem arte final.
- Os vizinhos foram pesquisados agora, com link.

## Armadilhas

- **Lista de recursos no lugar de conceito.** "Tem crafting, clima e multiplayer" não diz o que se sente.
- **Elogiar por educação.** Se a ideia tem um furo, diga qual e proponha um conserto. O usuário está decidindo onde gastar meses.

## Depois

`gd-loop-mecanicas` transforma a fantasia em ações. Parceira: `prototype-fast`.
