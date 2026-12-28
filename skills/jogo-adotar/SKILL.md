---
name: jogo-adotar
description: Identifica um projeto de jogo já existente na Unity ou na Unreal que não usa este conjunto, analisa código, cenas, documentos e histórico, e o converte para a estrutura de docs, fases e tarefas. Use quando falarem em projeto já começado, "assumi esse jogo", "não lembro como fiz", migrar do BMAD, documentar o que existe ou aplicar estas skills em jogo em andamento. Não use para jogo novo (jogo-maestro) nem para investigar um defeito (jogo-correcao).
---

# Adotar um jogo que já existe

**Objetivo único:** transformar um projeto sem estas skills em um que a `jogo-maestro` conduz, sem tocar em nada do jogo.

O script junta os fatos e monta a base. Você faz o que ele não consegue: entender o jogo e separar o que importa.

## 1. Analisar (só leitura)

```bash
uv run scripts/adotar.py analisar --raiz PASTA_DO_JOGO
```

Ele detecta engine e versão, pacotes ou plugins, cenas, tamanho do código, forma de salvar, testes, histórico do git, anotações `TODO` e `FIXME`, documentos soltos e saída do BMAD. No fim sugere trilha e fase.

Mostre ao usuário em poucas linhas: o que é, em que estado está, trilha e fase sugeridas. Pergunte **uma coisa**: o que ele quer fazer agora com o jogo? É o que decide onde olhar fundo.

Se não houver git, pare e resolva isso primeiro (`jogo-ferramentas`).

## 2. Converter

```bash
uv run scripts/adotar.py aplicar --raiz PASTA_DO_JOGO --trilha rapida --fase construcao
```

Cria só em `docs/` e, se não existir, `CHANGELOG.md`. Nunca sobrescreve. O que ele faz:

| Do projeto | Vira |
|---|---|
| Fatos detectados | `docs/tecnico/raio-x.md`, com partes "A completar" |
| `sprint-status.yaml` do BMAD | Entregas e tarefas com o estado traduzido; as feitas entram como feitas |
| Documentos que já existiam | Lista de origem no raio-x. Ficam onde estão |
| `TODO` e `FIXME` | Lista no raio-x, para você triar |

## 3. Entender

Leia o projeto e complete o raio-x. Só o que foi lido vira afirmação, com o arquivo de onde veio.

1. **Siga o jogo rodando:** o que abre, como começa a partida, como termina, onde salva.
2. **Sistemas:** nome, onde está, do que depende, estado (funciona, pela metade, abandonado). Vá fundo só nos que o próximo trabalho toca.
3. **Números do jogo:** em asset, em tabela ou espalhados no código? Decide o custo de balancear.
4. **Regras que o código já segue:** nomes, pastas, eventos. O código novo imita o existente.
5. **Riscos:** arquivo de que tudo depende, pacote obsoleto, salvamento sem versão.
6. **"Não olhei":** obrigatório. Sem isso, quem lê acha que foi tudo conferido.

Pesquise a versão da engine e dos pacotes principais: algum está sem suporte ou obsoleto?

## 4. Escrever o design que faltava

Crie `docs/design/jogo.md` (modelo na `jogo-maestro`), **deduzido do jogo que existe**: loop, pilares prováveis, o que está pronto. Marque cada dedução com `(dedução)` e peça confirmação só das que mudam o próximo passo.

Se já existe um documento de design, compare com o jogo. Onde diferem, **o jogo é o fato** e o documento é intenção: aponte a diferença e pergunte qual vale.

Na trilha completa, separe em `conceito.md`, `loop.md` e `escopo.md` quando o trabalho pedir, não no primeiro dia.

## 5. Triar

- `TODO` ainda verdadeiro e importante vira tarefa. O resto fica na lista ou é descartado. Trezentos `TODO` não viram trezentas tarefas.
- `FIXME` e defeito visto viram correção com gravidade (`jogo-correcao`).
- Ideias vão para `docs/melhorias.md`.
- Tarefas trazidas do BMAD: confira as "feitas" que o próximo trabalho usa.

**Não conserte nada durante a adoção.** Uma mudança misturada com a conversão não tem como ser conferida.

## 6. Entregar para a maestro

1. `uv run ../jogo-maestro/scripts/projeto.py situacao --raiz PASTA_DO_JOGO` sem erro.
2. Ofereça a linha do `CLAUDE.md` que está no README do conjunto.
3. Um commit só com os documentos: `docs: adota o conjunto de skills de jogo`.
4. Diga o próximo passo.

## Trilha e fase

O script sugere; você confirma.

| Sinal | Fase |
|---|---|
| Há versão publicada ou marca `v1` | `evolucao` |
| Tem código e cenas, ainda não saiu | `construcao` |
| Só teste ou protótipo | `ideia` |
| Parado há mais de um ano | Pergunte se o objetivo é retomar ou encerrar |

## Conferir

- `git status` mostra mudança só em `docs/` e `CHANGELOG.md`.
- Todo sistema citado tem um caminho que existe.
- Alguém novo roda o projeto lendo só o raio-x.

## Armadilhas

- **Documentar tudo.** Um raio-x de 40 páginas envelhece antes de ser lido.
- **Vontade de reescrever.** Código feio que funciona fica. Proponha troca só se ela destrava o que o dono quer.
- **BMAD e este conjunto juntos.** Depois de converter, escolha quem conduz. Os arquivos do BMAD ficam como histórico.

## Skills para usar junto

`using-unity` (project-auditor-fixes), `jogo-ferramentas`, `jogo-arquitetura`.
