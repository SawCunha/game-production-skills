---
name: jogo-lancamento
description: Prepara e publica uma versão do jogo, a primeira ou uma atualização, com congelamento, conferência em máquina limpa, número de versão, notas, plano de volta e acompanhamento. Use quando falarem em lançar, publicar, release, versão 1.0, atualização, patch, notas da versão, changelog, demo ou acesso antecipado. Não use para cadastro, página e regras de cada loja (loja-steam, loja-epic, loja-xbox) nem para configurar o build (parceiras unity-build-pipeline, unreal-packaging).
---

# Lançamento de uma versão

**Objetivo único:** pôr uma versão nas mãos de quem joga sem surpresa, e saber em seguida se deu certo.

Serve para a 1.0 e para cada atualização. O que muda é o tamanho da lista.

## Antes de escrever, pesquise

1. **Como funciona:** regras atuais da loja (prazo de aprovação, imagens, classificação indicativa, declaração de uso de IA). Elas mudam: leia na página oficial, hoje.
2. **Como é aplicado:** a página de loja de 3 jogos vizinhos que foram bem.
3. **O que se espera:** o que seria um bom resultado em 7 dias? Escreva antes de publicar.

## Em quais lojas

Escolha na fase de plano. Cada loja é uma skill e uma tarefa com prazo próprio.

| | `loja-steam` | `loja-epic` | `loja-xbox` | `itch-publish` |
|---|---|---|---|---|
| Taxa por jogo | US$ 100 | US$ 100 | Nenhuma no cadastro | Nenhuma |
| Parte das vendas | 30% até US$ 10 mi | 0% até US$ 1 mi por ano, depois 12% | 12% no PC, 30% no console | Você escolhe |
| Comece antes | 60 dias | 60 dias | 4 meses | No dia |
| O que mais atrasa | 30 dias após a taxa, 14 de página pública | Contratos, crossplay | Certificação | Nada |
| Máquina para enviar | Qualquer | Windows ou Mac | Windows | Qualquer |

**Para a primeira vez, uma loja.** Lançar em três no mesmo dia multiplica por três as revisões e os defeitos. Uma ordem que costuma funcionar: itch.io para testar, Steam para lançar, Epic e Xbox quando a 1.0 estiver estável.

Se forem várias: a data de lançamento é a da **mais lenta**, o build sai do mesmo commit, e conquistas, nuvem e entrada ficam atrás de uma camada só no código.

## Número da versão

`maior.menor.conserto`, por exemplo 1.2.1:

- **conserto**: só correções.
- **menor**: novidade, e o salvamento antigo continua abrindo.
- **maior**: muda o jogo de verdade ou não abre o salvamento antigo.

## Passos

1. **Feche o conteúdo.** Da lista em diante, só entra correção `bloqueia` ou `alta`. Conserto de última hora é a maior fonte de defeito novo.
2. **Crie** `docs/lancamentos/v1.0.0.md` com o modelo abaixo.
3. **Gere o build final** a partir de um commit marcado. Teste **esse arquivo**, não o do editor.
4. **Teste em máquina limpa**, sem engine instalada, com conta nova. É aqui que aparece a dependência esquecida.
5. **Percorra a lista** e marque só o que foi visto.
6. **Escreva as notas** para quem joga: o que ganhou, o que foi consertado. Sem nome de classe nem id.
7. **Prepare a volta:** como restaurar a versão anterior e o que acontece com o salvamento.
8. **Publique** com a skill da loja: `loja-steam`, `loja-epic`, `loja-xbox` ou a parceira `itch-publish`. Publicar é decisão do usuário: mostre o resumo e espere o sim.
9. **Baixe da loja e jogue**, como um jogador qualquer.
10. **Registre:** `estado: publicada`, marca no git (`v1.0.0`), `versao_publicada` em `ESTADO.md`, e "Próxima versão" do `CHANGELOG.md` ganha número e data.
11. **Acompanhe:** nas primeiras 48 horas, olhe relatos e travamentos todo dia. Não lance na sexta à noite se ninguém estará por perto no sábado.

## Entrega: `docs/lancamentos/vX.Y.Z.md`

```markdown
---
estado: preparando
---
# vX.Y.Z
Objetivo desta versão: / Bom resultado em 7 dias:
## Sempre
- [ ] Do início ao fim no build final
- [ ] Máquina limpa e conta nova
- [ ] Salvar, fechar, abrir, continuar
- [ ] Salvamento da versão anterior abre
- [ ] Nenhuma correção `bloqueia` ou `alta` aberta
- [ ] Desempenho na máquina mais fraca prometida
- [ ] Número da versão visível no jogo
- [ ] Jeito fácil de relatar problema
- [ ] Como voltar atrás: ___
## Só na primeira
- [ ] Página da loja: texto, imagens, vídeo, requisitos
- [ ] Classificação indicativa e declarações da loja
- [ ] Opções: volume, tela, controles, idioma
- [ ] Créditos e licenças de tudo que não é seu
- [ ] Privacidade, se coleta algum dado
- [ ] Prazo de aprovação de cada loja conferido
- [ ] Lista "Conferir" da skill de cada loja
## Notas para quem joga
## Depois de publicar
| Data | O que se viu | Virou |
```

## Conferir

- Todo item marcado foi feito neste build. Item que não se aplica fica riscado, com o motivo.
- O arquivo publicado é o mesmo que foi testado.
- Alguém além de quem fez instalou e jogou.

## Armadilhas

- **Lançar para aprender o que um playtest ensinaria.** A primeira impressão na loja acontece uma vez.
- **Licença de asset e fonte** descoberta tarde. Confira na lista, não de memória.
- **1.0 perfeita que nunca sai.** Se as condições estão cumpridas, o resto vai para `docs/melhorias.md`.

## Depois

Fase `evolucao` e `jogo-melhoria`.
