---
name: jogo-mudanca
description: Conduz uma mudança de rumo no jogo, medindo o impacto em design, tarefas, código e prazo antes de decidir, e atualiza os documentos afetados. Use quando falarem em mudar uma decisão, "o plano não funciona mais", correct course, trocar mecânica, engine ou escopo, cortar sistema, pivô, M001 ou quando um playtest derrubar uma ideia. Não use para mudança pequena dentro do plano (jogo-tarefa) nem para defeito (jogo-correcao).
---

# Mudança de rumo

**Objetivo único:** decidir uma mudança grande sabendo o que ela custa, e deixar todos os documentos dizendo a mesma coisa.

## É mudança ou é tarefa?

É mudança se mexe em **pelo menos um**: pilar, decisão travada em `ESTADO.md`, escopo essencial, arquitetura, ou três ou mais tarefas já escritas. Se não, use `jogo-tarefa` e economize o processo.

## Passos

1. **Crie:** `uv run ../jogo-maestro/scripts/projeto.py nova mudanca "Nome" --raiz .`
2. **Escreva o motivo com evidência:** playtest, medida, defeito, limite técnico, prazo. "Tive uma ideia melhor" vale, mas escreva o que ela resolve que hoje está ruim.
3. **Pesquise:** outro jogo fez essa troca? O que aconteceu? Uma versão pequena testa isso em um dia?
4. **Levante o impacto**, abrindo cada documento de verdade:

   | Onde | Pergunta |
   |---|---|
   | Conceito | Algum pilar deixa de valer? |
   | Loop, economia, dificuldade | Que números caem? |
   | Níveis | Que fase precisa ser refeita? |
   | Arquitetura | Que sistema muda? O salvamento muda? |
   | Tarefas | Quais mudam, quais morrem, quais nascem? |
   | Escopo | Quanto custa e o que sai no lugar? |
   | Jogadores | Se já publicou, o que acontece com quem joga? |

5. **Monte até três opções.** Uma delas é sempre **não mudar**. As outras costumam ser: ajustar dentro do plano, voltar atrás em algo feito, ou cortar escopo.
6. **Recomende uma**, com o motivo. A decisão é do usuário: apresente e espere.
7. **Se aceita**, na mesma sessão:
   - atualize cada documento da tabela "O que muda";
   - cancele e crie tarefas;
   - troque a decisão em `ESTADO.md`, com data e motivo, e o id da mudança;
   - `estado: aceita`.
8. **Se recusada**, `estado: recusada` com o motivo. É o que evita a mesma conversa daqui a um mês.

Mudança que acrescenta trabalho precisa dizer o que sai. Sem isso, ela é aumento de escopo disfarçado.

## Entrega

`docs/producao/mudancas/M001-nome.md` preenchido e os documentos atualizados. Mostre ao usuário:

```
Mudança: ___
Por quê: ___
Custa: ___ | Joga fora: ___ | Sai do escopo: ___
Recomendo: ___
```

## Conferir

- Uma busca pelo termo antigo em `docs/` não acha instrução que contradiz a decisão nova.
- Nenhuma tarefa aberta ainda pede o jeito antigo.
- Os arquivos antigos continuam no histórico do git.

## Armadilhas

- **O que já foi gasto não é argumento.** A pergunta é o que falta gastar em cada caminho.
- **Mudar por cansaço.** No meio do projeto toda ideia nova parece melhor. Se não há evidência, faça o teste de um dia antes.
- **Três mudanças grandes seguidas** indicam conceito fraco. Volte para `gd-conceito`.

## Depois

`jogo-maestro` para rever a fase, `jogo-entregas` se a ordem mudou.
