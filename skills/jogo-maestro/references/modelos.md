# Modelos e pastas

## Conteúdo
- Árvore de pastas
- ESTADO.md
- jogo.md (trilha rápida)
- Cabeçalhos e estados

## Árvore de pastas

```
docs/
├── ESTADO.md                 fase, trilha, decisões travadas, histórico
├── design/                   o que o jogo é
│   ├── jogo.md               trilha rápida: tudo em uma página
│   ├── conceito.md, loop.md, escopo.md, ...   trilha completa
│   ├── niveis/
│   └── playtests/
├── tecnico/                  como é feito
│   ├── arquitetura.md        trilha completa
│   └── raio-x.md             projeto que já existia
├── producao/                 o trabalho
│   ├── entregas/             E01-nome.md (trilha completa)
│   ├── tarefas/              T001-nome.md
│   ├── correcoes/            C001-nome.md
│   └── mudancas/             M001-nome.md
├── melhorias.md              ideias e pedidos ainda não escolhidos
├── lancamentos/              v1.0.0.md
└── encerramento.md
CHANGELOG.md                  o que mudou, para quem joga
```

## ESTADO.md

```markdown
---
trilha: rapida
fase: ideia
engine: Unity 6000.7
versao_publicada: nenhuma
---
# Estado do jogo

## Decisões travadas
| Data | Decisão | Motivo |

## Dúvidas abertas

## Histórico
| Data | O que mudou de fase ou de trilha | Evidência |
```

## jogo.md (trilha rápida)

```markdown
# [Nome provisório]
**Em uma frase:**
**O jogador:** é ___ que precisa ___, mas ___.
**Deve sentir:**
**Pilares:** 1. ___ (por isso não teremos ___) 2. ___ 3. ___

## Loop
O jogador ___ para ___, o que permite ___.
Mecânicas: [nome, regra com números, como falha]

## Dúvida mortal
Se ___ for falso, o jogo não funciona. Testo com ___.
Resposta do teste (data):

## Cabe no tempo
Tenho ___ h até ___. Entra: ___. Fica fora: ___. Se atrasar, corto primeiro: ___.

## Técnico
Engine, plataforma, pacotes, onde ficam os números, regras para o código.

## Pronto quando
[3 a 5 frases que se conferem jogando]
```

## Cabeçalhos e estados

Todo arquivo em `producao/` começa com um cabeçalho que o script lê.

| Tipo | Campos | Estados |
|---|---|---|
| Entrega | id, estado | `fila`, `fazendo`, `feita`, `cancelada` |
| Tarefa | id, estado, entrega, skills | `fila`, `pronta`, `fazendo`, `revisar`, `feita`, `cancelada` |
| Correção | id, estado, gravidade | os mesmos da tarefa |
| Mudança | id, estado | `proposta`, `aceita`, `recusada` |

- **fila**: só a ideia. **pronta**: ficha completa, dá para começar. **revisar**: feita, falta conferir no jogo.
- **Gravidade**: `bloqueia` (não dá para jogar ou perde o progresso), `alta`, `media`, `baixa`.

Crie com o script, que numera sozinho:

```bash
uv run scripts/projeto.py nova tarefa "Torre atira no mais próximo" --raiz . --entrega E01
uv run scripts/projeto.py nova correcao "Drone atravessa o muro" --raiz . --gravidade alta
uv run scripts/projeto.py nova mudanca "Trocar rotas fixas por labirinto" --raiz .
uv run scripts/projeto.py nova entrega "Uma rota jogável" --raiz .
```
