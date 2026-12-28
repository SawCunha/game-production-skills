---
name: jogo-maestro
description: Conduz um projeto de jogo na Unity ou na Unreal do início ao fim e depois dele, dizendo a fase, o próximo passo e a skill certa, com trilha rápida para jogo pequeno e completa para jogo complexo. Use quando pedirem para criar um jogo, "por onde começo", "o que falta", "próximo passo", retomar um projeto, ver a situação, mudar de fase ou encerrar. Não use para tarefa única já definida (vá direto à skill dela, como jogo-tarefa, jogo-correcao ou gd-balanceamento).
---

# Maestro do jogo

**Objetivo único:** saber onde o projeto está e chamar a skill certa para o próximo passo. O maestro não projeta, não monta cena e não escreve código.

## Primeiro, veja a situação

```bash
uv run scripts/projeto.py situacao --raiz PASTA_DO_JOGO
```

O script lê `docs/`, mostra a fase, o quadro de tarefas, os problemas e um próximo passo. Ele calcula tudo a partir dos documentos, então não existe um segundo arquivo de status para manter. Se não der para rodar Python, leia `docs/ESTADO.md` e o cabeçalho dos arquivos em `docs/producao/`.

O próximo passo do script é uma sugestão. Se o usuário pediu outra coisa, faça o que ele pediu e avise em uma linha se algo ficou para trás.

## O ciclo de vida

| Parte | Fase | Pergunta | Skills | Só avança quando |
|---|---|---|---|---|
| **Início** | `ideia` | Vale a pena? | `gd-ideia`, `gd-conceito`, `gd-loop-mecanicas`, protótipo, `gd-playtest` | Gente de fora jogou o protótipo e a dúvida mortal foi respondida |
| **Início** | `plano` | O que vamos fazer e em que ordem? | `gd-escopo-producao`, `jogo-arquitetura`, `jogo-entregas` e as `gd-` de sistemas | Existe uma primeira entrega jogável, quebrada em tarefas |
| **Meio** | `construcao` | O que falta para o jogo ficar completo? | `jogo-tarefa`, `jogo-entregas`, skills de editor, parceiras de código | Dá para jogar do início ao fim e não há correção que bloqueia |
| **Fim** | `lancamento` | Pode ir para o público? | `jogo-lancamento` | Versão publicada e conferida por quem baixou da loja |
| **Depois** | `evolucao` | O que melhorar agora? | `jogo-melhoria`, `jogo-correcao`, `jogo-lancamento` | Não termina: cada volta gera uma versão |
| **Depois** | `encerrado` | O que fica guardado? | maestro (abaixo) | Encerramento escrito |

Valem em qualquer fase: `jogo-correcao` (defeito), `jogo-mudanca` (o plano não serve mais) e `gd-playtest`.

Se a pasta tem um jogo e não tem `docs/ESTADO.md`, use `jogo-adotar`: ela converte o projeto para esta estrutura.

Preparar a máquina e ligar o Claude ao editor é com `jogo-ferramentas`. Gráficos têm três skills: `grafico-upscaling` (DLSS, FSR e outros), `grafico-directx12` e `grafico-vulkan`. Código tem seis: `codigo-qualidade-csharp`, `codigo-qualidade-cpp`, `codigo-testes-unity`, `codigo-testes-unreal`, `codigo-desempenho` e `codigo-documentacao`. Arte 2D tem oito, da `arte-direcao-2d` à `arte-importar-2d`, com programas grátis. História é `gd-historia`; fase 2D, `gd-fases-2d`. VR e realidade aumentada: `xr-vr` e `xr-ra`. Publicação tem uma skill por loja: `loja-steam`, `loja-epic` e `loja-xbox`.

## Escolha a trilha

| | Rápida | Completa |
|---|---|---|
| Para | Jogo pequeno, jam, primeiro jogo, 1 pessoa | Vários sistemas, muito conteúdo, meses, 2 a 5 pessoas |
| Documento de design | Um só: `docs/design/jogo.md`, uma página | Um por assunto em `docs/design/` |
| Técnico | Uma seção dentro de `jogo.md` | `docs/tecnico/arquitetura.md` |
| Entregas | Dispensadas, só tarefas | `E01`, `E02`..., cada uma jogável |
| Tarefa, correção, mudança e versão | Igual | Igual |

Na dúvida, comece na rápida. **Passe para a completa** quando aparecer um destes sinais: mais de 10 tarefas abertas, entrou outra pessoa, ou uma decisão já foi esquecida e refeita. Para passar, separe as seções de `jogo.md` nos arquivos por assunto e troque `trilha` em `ESTADO.md`. Nada se perde.

Na trilha rápida, `gd-conceito`, `gd-loop-mecanicas` e `gd-escopo-producao` escrevem em seções de `jogo.md`, só com o essencial. Modelo em `references/modelos.md`.

## Começar

1. Pergunte só o que muda o caminho: a ideia, a engine (se não houver projeto) e o tempo disponível. Deduza o resto.
2. Crie a base:

   ```bash
   uv run scripts/projeto.py iniciar --raiz PASTA_DO_JOGO --trilha rapida --engine "Unity 6000.7"
   ```

3. Comece o primeiro passo na mesma resposta. Não entregue só um plano.

**Escolha da engine**, se faltar: Unity para 2D, mobile, jogo pequeno ou médio e quem vem de C# ou Java. Unreal para 3D realista, mundo aberto e quem prefere Blueprint ou C++. Trocar depois da primeira entrega custa refazer quase todo o conteúdo.

Versão da engine se lê no projeto: `ProjectSettings/ProjectVersion.txt` ou `EngineAssociation` no `.uproject`.

## Continuar

1. Rode a situação.
2. Carregue **uma** skill, a do próximo passo, e entregue a ela os documentos que já existem. Se ela não aparece na sua lista, está na biblioteca: `uv run scripts/rota.py buscar "gd-economia"` mostra o arquivo para ler.
3. Precisa de uma skill de fora (código, interface, som, loja)? Não abra várias para comparar. Pergunte ao script, que lê no disco e responde em poucas linhas:

   ```bash
   uv run scripts/rota.py buscar "salvar progresso" --engine unity
   ```

   Ele diz se é para `chamar` (instalada) ou `ler` (na biblioteca) e mostra o caminho. Use uma, no máximo duas por tarefa, e grave o nome em `skills:` na ficha. Detalhes em `references/roteamento.md`.
4. No fim, atualize o arquivo da tarefa e, se mudou, `ESTADO.md`.

## Mudar de fase

Só com a condição da tabela cumprida **com evidência**: build que roda, vídeo ou anotação de playtest. O script confere arquivos, não qualidade, então faça você a pergunta que ele não faz. Troque `fase` em `ESTADO.md` e anote a data em "Histórico".

Se o usuário quiser avançar sem a condição, diga o risco uma vez, registre a escolha e siga.

## Encerrar

Quando não haverá mais versões: `docs/encerramento.md` com a última versão, onde estão o código e os arquivos de arte, como gerar o build de novo, contas e serviços que precisam ser desligados, 3 lições. Fase `encerrado`. Cancelar um projeto também é encerramento, e a lição costuma valer mais.

## Resposta ao usuário

Poucas linhas: fase, o que está feito, próximo passo. Um próximo passo só, porque uma lista de oito devolve a decisão que ele pediu para você tomar.

## Armadilhas

- **Papel demais.** Documento que ninguém vai ler de novo não deve nascer. Se uma tarefa leva 20 minutos, a ficha dela leva 2.
- **Arte antes do protótipo testado.** É a causa clássica de retrabalho.
- **Reabrir decisão travada** sem evidência nova. Se há evidência, use `jogo-mudanca`.
- **Dois maestros.** `router` e `game-loop` do awesome-gamedev, e os agentes do BMAD, também conduzem. Use um só.

## Referências

- `references/modelos.md`: modelos de `ESTADO.md`, `jogo.md` e a árvore de pastas. Leia ao iniciar ou trocar de trilha.
- `references/roteamento.md`: como achar e executar outra skill gastando pouco. Leia na primeira vez que precisar de uma de fora.
- `references/parceiras.md`: tabela das skills de fora. Leia só se não houver terminal para rodar o `rota.py`.
