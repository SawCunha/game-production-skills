---
name: jogo-entregas
description: Divide um jogo em entregas jogáveis e em tarefas pequenas, na ordem certa, e fecha cada entrega com o que foi aprendido. Use quando falarem em épicos, stories, backlog, quebrar em tarefas, "o que faço primeiro", sprint, planejar a próxima etapa, fechar etapa ou retrospectiva do jogo. Não use para decidir o que cabe no tempo (gd-escopo-producao), fazer uma tarefa (jogo-tarefa) nem escolher melhorias de jogo publicado (jogo-melhoria).
---

# Entregas e tarefas

**Objetivo único:** transformar o plano em pedaços que se jogam, em ordem, e aprender com cada um que termina.

- **Entrega**: um conjunto que, no fim, deixa algo novo para jogar. Na trilha rápida não existe; o jogo inteiro é uma entrega só.
- **Tarefa**: cabe em uma sessão de trabalho e termina com algo que se vê no jogo.

## Antes de escrever, pesquise

1. **Como funciona:** leia `jogo.md`, ou `escopo.md`, `loop.md` e `arquitetura.md`.
2. **Como é aplicado:** veja nas tarefas feitas quanto levou o tipo de coisa que vem agora.
3. **O que se espera:** o que alguém de fora vai poder jogar quando isto acabar?

## Planejar

1. **Primeira entrega: o loop inteiro, feio.** Um inimigo, uma torre, uma rota, ganhar e perder. Fatiar por camada ("todo o sistema de torres", depois "todos os inimigos") deixa o jogo sem rodar por semanas.
2. **Ordene as próximas** por risco primeiro, depois por valor para quem joga.
3. **Crie os arquivos:** `uv run ../jogo-maestro/scripts/projeto.py nova entrega "Nome" --raiz .`
4. **Detalhe só a entrega atual.** As outras ficam com uma frase. Tarefa escrita com meses de antecedência será refeita.
5. **Quebre em tarefas**, de 3 a 8 por entrega, cada uma com **um** resultado. Se o título precisa de "e", provavelmente são duas.
6. **Cubra os três tipos** em cada entrega: jogo (regra, conteúdo), editor (cena, luz, câmera) e base (salvar, build).
7. **Marque dependências** no texto da tarefa e ordene por elas.
8. **Última tarefa de toda entrega:** gerar o build e testar com alguém.

### Exemplo

Entrega `E01 Uma rota jogável`:

| Tarefa | Resultado que se vê |
|---|---|
| T001 Drone anda pela rota | Um cubo vai do início à base |
| T002 Torre atira no mais próximo | O drone some depois de alguns tiros |
| T003 Base com vida e derrota | A partida acaba quando a base cai |
| T004 Sucata compra torre | Dá para decidir entre gastar e guardar |
| T005 Build e teste com 3 pessoas | Anotação de playtest |

## Conferir antes de começar a construir

Esta é a checagem que evita descobrir buraco no meio do caminho:

- Todo item "essencial" do escopo está em alguma entrega.
- Toda tarefa serve a um item do escopo. Se não serve, sai.
- Cada entrega termina jogável por si.
- Nenhuma tarefa depende de outra que vem depois.
- O que é risco técnico está nas primeiras.

## Fechar uma entrega

1. Jogue a entrega inteira, seguindo o "Pronto quando" dela.
2. Tarefa que não terminou: passe para outra entrega ou cancele, com motivo. Não deixe aberta em entrega fechada.
3. Preencha **Fechamento** em três linhas: o que funcionou, o que atrapalhou, o que a próxima muda.
4. Escolha **uma** mudança de processo para testar. Lista de dez lições não muda nada.
5. O que virou regra vai para `arquitetura.md` ou `CLAUDE.md`. Lição que fica só no fechamento se perde.
6. Compare o previsto com o feito e ajuste `escopo.md` se a diferença for grande.
7. Se algo aprendido derruba o plano, abra uma `jogo-mudanca`.

## Armadilhas

- **Entrega de infraestrutura pura.** Se ninguém pode jogar nada novo, junte com algo que se veja.
- **Reunião e cerimônia.** Para uma pessoa, fechar uma entrega leva 15 minutos.
- **Tarefa "melhorar o jogo".** Sem resultado visível, ela nunca termina.

## Depois

`jogo-tarefa` para a primeira da fila.
