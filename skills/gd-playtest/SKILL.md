---
name: gd-playtest
description: Planeja, conduz e analisa playtests, da hipótese ao roteiro, perguntas neutras, registro do que foi visto e decisão do que mudar. Use quando falarem em playtest, testar com jogadores, feedback, questionário, "será que está divertido", métricas de jogo ou interpretar comentários de quem jogou. Não use para teste automatizado ou caça a bugs (parceiras web-game-playtest, ue-testing-debugging).
---

# Playtest

**Objetivo único:** descobrir se o jogador vive a experiência planejada e decidir o que mudar. O desenho do jogo é a hipótese e o playtest é o experimento.

## Antes de escrever, pesquise

Leia os documentos do trecho que será testado e `references/pesquisa.md`. Procure:

1. **Como funciona:** qual método responde à pergunta (observar, falar em voz alta, medir, perguntar)?
2. **Como é aplicado:** um roteiro usado em jogo parecido.
3. **O que se espera:** que resultado faria você *mudar de ideia*? Escreva antes. Sem isso, qualquer resultado confirma o que já se queria.

## Planejar

1. **Uma pergunta por teste**, com previsão: "8 de 10 colocam a primeira torre em até 30 s sem ajuda".
2. **Escolha quem.** Público-alvo e gente que nunca viu o jogo. Amigos servem para ver onde travam, não para dizer se é bom.
3. **Comece com 5 pessoas por rodada.** Problemas grandes aparecem logo. Para comparar números (quantos passam, qual versão vence), 5 é pouco: junte mais gente ou não conclua.
4. **Prepare o build** com o trecho certo, gravação de tela e um jeito de recomeçar.

## Conduzir

- Diga: "estamos testando o jogo, não você; não vou poder ajudar".
- **Fique calado.** Quem compra o jogo não terá você ao lado. Se perguntarem, devolva: "o que você tentaria?"
- Só ajude se travar de vez, e anote o minuto: é um defeito.
- Anote o que a pessoa **faz**, com horário, separado do que você acha.
- Pergunte depois, não durante, porque falar enquanto joga muda o jeito de jogar.

## Perguntas

| Evite | Prefira |
|---|---|
| Você gostou? | O que você contaria a um amigo sobre o jogo? |
| A torre azul é confusa? | O que cada torre faz? |
| Estava difícil? | Fale de um momento em que quase desistiu. |
| Que recurso você quer? | O que você tentou fazer e não deu? |

## Analisar

1. Liste os fatos com contagem: "4 de 5 não viram a porta".
2. Procure a **causa**. O jogador acerta ao dizer *onde* dói e costuma errar *como* consertar. "Quero mais vida" pode ser "não vi o golpe chegar".
3. Compare com a previsão: confirmou, derrubou ou não respondeu?
4. Escolha **até 3 mudanças**, pela gravidade vezes a frequência. Mudar dez coisas impede saber qual funcionou.
5. Teste de novo com gente nova.

## Entrega: `docs/design/playtests/AAAA-MM-DD.md`

```markdown
# Playtest AAAA-MM-DD
Pergunta: / Previsão: / Mudo de ideia se:
Build: / Participantes: [quantos, perfil, sem nome completo]
## Fatos
| Minuto | O que fez | Quantos de quantos |
## Resposta à pergunta
Confirmou / derrubou / não respondeu, porque ___
## Causas e mudanças
| Problema | Causa provável | Mudança | Skill | Como saberei que resolveu |
## Fica para depois
```

Peça permissão antes de gravar e não guarde dado pessoal de que não precisa. Com criança, a permissão é do responsável.

## Conferir

- Fatos e opiniões estão separados.
- Nenhuma conclusão em porcentagem com 5 pessoas. Escreva "3 de 5".
- Existe pelo menos um resultado que contraria você, ou você procurou e não achou.

## Armadilhas

- **Defender o jogo na sala.** Explicou, perdeu o teste.
- **Uma cena marcante apaga o resto.** Um ataque de riso não vale por quatro pessoas entediadas. Volte às anotações.
- **Usuário simulado não é jogador.** A IA pode revisar o roteiro e analisar notas, mas não substitui gente jogando. Nunca invente resultado de playtest.

## Depois

Volte à skill da causa. Cada mudança escolhida vira uma tarefa (`jogo-tarefa`), o que ficou para depois vai para `docs/melhorias.md`, e o que derruba uma decisão vira `jogo-mudanca`. Parceira para métricas: `instrument-game-telemetry`, dentro de `using-unity`.
