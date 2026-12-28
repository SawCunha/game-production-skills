---
name: jogo-correcao
description: Trata um defeito do jogo, do relato ao conserto comprovado, com gravidade, repetição, causa, correção e checagem para não voltar. Use quando falarem em bug, erro, travou, crash, "parou de funcionar", exceção, jogador relatou problema, C001 ou hotfix. Não use para jogo desequilibrado ou chato (gd-balanceamento, gd-dificuldade), pedido novo (jogo-tarefa) nem para queda geral de desempenho sem defeito (parceira performance-optimization).
---

# Correção de defeito

**Objetivo único:** fazer o defeito parar de acontecer pela causa, e provar isso.

## Passos

1. **Registre:** `uv run ../jogo-maestro/scripts/projeto.py nova correcao "Nome" --raiz . --gravidade alta`. O nome diz o que acontece ("Drone atravessa o muro"), não o palpite da causa.
2. **Classifique:**

   | Gravidade | Quando | Resposta |
   |---|---|---|
   | `bloqueia` | Não dá para jogar, trava, perde progresso | Para tudo |
   | `alta` | Atrapalha muita gente, sem contorno | Antes da próxima tarefa |
   | `media` | Atrapalha, mas há contorno | Próxima versão |
   | `baixa` | Detalhe | Junta com outra mudança por perto |

3. **Repita o defeito.** Anote versão, plataforma e passos. Sem repetir, não há como saber se consertou. Não repetiu? Peça gravação, log ou salvamento e acrescente um registro no ponto suspeito.
4. **Reduza:** cena menor, menos objetos, menos passos. O que sobrar aponta a causa.
5. **Pergunte o que mudou.** Funcionava antes? Ache o commit com `git bisect`.
6. **Pesquise:** a mensagem exata do erro, a versão da engine e o registro oficial de defeitos (Unity Issue Tracker, fóruns da Unreal). Pode ser defeito da engine.
7. **Ache a causa, com prova.** Separe o que você viu do que acha. Um teste que deveria falhar se a hipótese estiver certa vale mais do que três mudanças no escuro.
8. **Conserte a causa, com a menor mudança.** Uma checagem de nulo que esconde o erro não é conserto; às vezes é um remendo aceitável, e nesse caso registre como remendo.
9. **Procure irmãos:** o mesmo erro em outros lugares do código.
10. **Prove:** repita os passos originais, jogue uma volta do loop e, se for regra pura, crie um teste que falha sem o conserto.
11. **Feche:** causa, conserto e evidência no arquivo, uma linha no `CHANGELOG.md`, commit com o id.

Os estados são os da tarefa: `fila`, `pronta`, `fazendo`, `revisar`, `feita`.

## Correção urgente em jogo publicado

1. Parta da **versão publicada**, não do trabalho em andamento.
2. Só o conserto, nada mais.
3. Avise os jogadores onde eles já conversam: o que é, contorno, quando sai.
4. Teste com **salvamento real** da versão publicada.
5. Publique com `jogo-lancamento`, subindo o último número (1.2.0 para 1.2.1).
6. Traga o conserto para o trabalho em andamento. É o passo que mais se esquece, e o defeito volta na versão seguinte.

Se consertar demora, voltar para a versão anterior pode ser melhor. Confira antes se o salvamento novo abre na versão velha.

## Conferir

- Os passos do relato não mostram mais o defeito, no build e não só no editor.
- A causa está escrita em uma frase que explica **todos** os sintomas.
- Nenhum erro novo no Console ou no Output Log.

## Armadilhas

- **Sumiu sozinho.** Não sumiu. Deixe em `fila` com o que se sabe.
- **Consertar cinco coisas juntas.** Uma correção, um commit.
- **O defeito é de projeto.** Se a regra está implementada como escrita e o resultado é ruim, o caminho é `gd-` ou `jogo-mudanca`.

## Skills de código para usar junto

`using-unity` (fix-3d-physics-collisions, unity-pipeline, analyze-profiler-captures), `ue-testing-debugging`, `physics-tuning`.
