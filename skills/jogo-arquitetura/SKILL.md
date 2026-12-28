---
name: jogo-arquitetura
description: Decide e registra a base técnica de um jogo na Unity ou na Unreal, com sistemas, dados, comunicação, salvamento, metas de desempenho e regras que todo código segue. Use quando falarem em arquitetura do jogo, "como organizo o código", quais pacotes usar, estrutura dos sistemas, decisões técnicas ou contexto do projeto para a IA. Não use para escrever o código (parceiras de código) nem para organizar cenas (unity-editor-cena-prefabs, unreal-editor-mundo).
---

# Arquitetura do jogo

**Objetivo único:** tomar uma vez as decisões técnicas caras de mudar, e deixá-las escritas para pessoas e para a IA seguirem.

Na trilha rápida, isto cabe na seção "Técnico" de `jogo.md`, em umas 10 linhas. O documento separado é da trilha completa.

## Antes de escrever, pesquise

Leia `loop.md` e `escopo.md`. Procure:

1. **Como funciona:** o que a versão da engine já entrega pronto? Não construa o que ela traz.
2. **Como é aplicado:** como jogos do gênero resolvem o sistema mais difícil deste?
3. **O que se espera:** plataforma mais fraca, quadros por segundo e pior cena possível (quantos inimigos, projéteis, luzes).

Skills de apoio: `references/pesquisa.md` tem as decisões típicas por engine.

## Passos

1. **Ache as decisões caras.** Só entram as que custariam mais de alguns dias para desfazer. O resto o programador decide na hora.
2. **Liste os sistemas** que o loop pede, com uma responsabilidade cada, e desenhe quem conhece quem. As setas vão em um sentido só.
3. **Separe número de lógica.** Dado de design fica em asset ou tabela, para `gd-balanceamento` mexer sem código.
4. **Defina como os sistemas conversam:** chamada direta entre vizinhos, evento para quem está longe. Escolha um padrão só.
5. **Decida o salvamento cedo:** o que salva, quando, e um número de versão no arquivo desde o primeiro dia. Sem ele, a primeira atualização quebra o progresso de alguém.
6. **Defina o orçamento:** quadros por segundo, memória e a pior cena. Crie uma tarefa para montar essa cena e medir.
7. **Teste o mais arriscado primeiro**, em um experimento pequeno, antes de escrever a decisão como certa.
8. **Escreva as regras do código:** no máximo 10, só as que a IA ou uma pessoa nova erraria.
9. **Registre cada decisão com o motivo e o que a faria mudar.**

## Entrega: `docs/tecnico/arquitetura.md`

```markdown
# Arquitetura
Engine e versão: / Plataforma mais fraca: / Meta:
## Decisões
| # | Decisão | Motivo | Recusei | Muda se |
## Sistemas
| Sistema | Responsável por | Conhece | Onde fica |
## Dados do jogo
## Salvamento
[o quê, quando, versão do arquivo]
## Orçamento
| Medida | Meta | Pior cena | Medido em |
## Regras do código
1. ...
## Skills parceiras deste projeto
```

Copie as "Regras do código" para o `CLAUDE.md` do jogo, para valerem em toda sessão.

## Conferir

- Cada sistema do loop tem dono, e nenhum sistema existe sem uso no loop.
- Não há ciclo entre sistemas.
- Um número de balanceamento muda sem mexer em código.
- A decisão mais arriscada foi testada, ou está marcada como não testada com uma tarefa.

## Armadilhas

- **Preparar para um futuro que não está no escopo.** Multiplayer é a exceção: se vai ter, decide-se agora.
- **Padrão de empresa em jogo pequeno.** Camadas e interfaces para tudo atrasam. Quem vem de back-end costuma errar aqui: jogo muda regra toda semana, e código fácil de apagar vale mais do que código flexível.
- **Trocar versão da engine no meio.** Só com motivo escrito, em ramo separado.

## Depois

`jogo-entregas`. Parceiras: `unity-scriptableobjects`, `save-systems`, `ue-gameplay-framework`, `performance-optimization`.
