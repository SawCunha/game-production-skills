---
name: jogo-tarefa
description: Leva uma tarefa do jogo do pedido ao pronto em um fluxo só, com ficha curta, execução no editor ou no código, conferência no jogo e registro. Use quando pedirem para criar, implementar ou mudar uma coisa no jogo, "faz a próxima tarefa", "adiciona X no meu jogo", T001 ou uma história pronta para fazer. Não use para defeito (jogo-correcao), pedido que derruba decisões do projeto (jogo-mudanca) nem para planejar várias tarefas (jogo-entregas).
---

# Uma tarefa, do pedido ao pronto

**Objetivo único:** entregar uma coisa pequena funcionando no jogo, com registro de que funciona.

## O fluxo

`fila` → `pronta` → `fazendo` → `revisar` → `feita`

Troque o campo `estado` no arquivo a cada passo. É o que permite parar no meio e retomar outro dia.

### 1. Preparar (fila → pronta)

1. Pedido sem tarefa? Crie: `uv run ../jogo-maestro/scripts/projeto.py nova tarefa "Nome" --raiz .`
2. **Veja o tamanho.** Mais de um resultado independente: separe em duas. Mais de uma sessão: corte.
3. **Veja o encaixe.** Contraria um pilar, uma decisão travada ou o escopo? Pare e use `jogo-mudanca`.
4. **Pesquise o que importa:** como funciona no projeto hoje (leia o código e a cena), como se faz nesta versão da engine, e o que quem joga espera ver.
5. **Preencha a ficha.** "Pronto quando" se confere jogando:

   - Fraco: "torre funcionando bem".
   - Forte: "Dado um drone a 5 m, quando ele entra no alcance, então a torre atira em até 0,5 s".

6. **Escolha a skill agora** e grave em `skills:`. Se for de fora: `uv run ../jogo-maestro/scripts/rota.py buscar "assunto" --engine unity`. Quem for fazer não procura de novo.
7. Se faltar uma decisão que é do usuário, pergunte agora, uma vez. O resto decida e anote.

Em mudança mínima (cor, número, texto), a ficha pode ter três linhas: resultado, pronto quando, evidência.

### 2. Fazer (fazendo)

1. **Uma por vez.** Ideia que surgir no caminho vai para `docs/melhorias.md`, não para esta tarefa.
2. **Ponto de volta:** commit antes de começar.
3. **Chame a skill do assunto:** `unity-editor-*` ou `unreal-editor-*` para o editor, `gd-*` para decisão de design, de fora para código, interface e som. A escolhida já está em `skills:` na ficha.
4. **Siga as regras** de `arquitetura.md` ou da seção Técnico.
5. **Primeiro a versão mais simples que cumpre o "Pronto quando".** Depois melhore, se couber.
6. Teste automático para regra pura (dano, economia, salvamento). Para sensação, jogar é o teste. O tipo certo de teste está em `codigo-testes-unity` ou `codigo-testes-unreal`.

### 3. Revisar (revisar)

Troque de papel: agora você procura defeito no trabalho de outra pessoa.

- [ ] Cada "Pronto quando" foi testado **no jogo rodando**, um a um.
- [ ] Tentei quebrar: duas ações juntas, zero recurso, pausa, alvo que some, recomeçar a partida.
- [ ] O que já funcionava continua. Joguei uma volta do loop.
- [ ] Console ou Output Log sem erro novo.
- [ ] Sem número de design solto no código e sem sobra de teste.
- [ ] Só mexi no que a tarefa pedia.

Se a sessão puder, peça a revisão a uma conversa nova, que não viu a construção: quem fez enxerga o que queria fazer.

Reprovou? Volta para `fazendo` com o motivo escrito.

### 4. Fechar (feita)

1. Em **Evidência**: o que foi testado, como, e a captura, o vídeo ou o commit. Se algo **não** pôde ser testado, por exemplo porque o editor não estava ligado, escreva isso e deixe em `revisar`.
2. Decisão nova vai para `ESTADO.md`. Documento de design que ficou diferente do jogo é atualizado agora.
3. Se quem joga nota a diferença, acrescente uma linha em "Próxima versão" no `CHANGELOG.md`.
4. Commit com o id: `T012 Torre atira no mais próximo`.
5. Sugira uma conversa nova para a próxima tarefa. O estado está nos arquivos, e o contexto volta limpo.

## Resposta ao usuário

O que mudou no jogo, como conferir em um minuto, o que ficou de fora e qual é a próxima tarefa.

## Armadilhas

- **"Feita" sem rodar.** Código que compila não é tarefa pronta.
- **Aproveitar e arrumar outra coisa.** Vira duas mudanças em um commit e ninguém sabe qual quebrou.
- **Travou?** Depois de três tentativas diferentes sem avanço, pare. Escreva o que tentou, reduza a tarefa ou abra uma mudança.
