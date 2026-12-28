---
name: gd-ideia
description: Pesquisa, entende e constrói a ideia inicial de um jogo, procurando se já existe algo igual ou parecido na Steam, itch.io, celular, consoles, GitHub, game jams e jogos em desenvolvimento, com veredito honesto e saídas para diferenciar. Use quando disserem "tive uma ideia de jogo", "já existe um jogo assim?", "essa ideia é original?", "tem concorrente?", validar ideia, pesquisar mercado ou "me ajuda a ter uma ideia". Não use para fechar pilares e público de uma ideia já pesquisada (gd-conceito).
---

# Da ideia solta à ideia pesquisada

**Objetivo único:** saber o que a ideia é de verdade, o que já existe parecido, e que versão dela vale prototipar.

Existir algo parecido **não** mata a ideia. Prova que há gente interessada. O que mata é descobrir depois de seis meses que o seu é a versão pior.

## 1. Entender: desmonte a ideia

Ideia vem embrulhada em tema. A busca só funciona pelas partes:

| Parte | Pergunta | Exemplo |
|---|---|---|
| **Verbo** | O que se faz a cada 10 segundos? | Jogar mal de propósito |
| **Objetivo** | O que se quer? | Que o outro ganhe |
| **Tensão** | O que atrapalha? | Ele não pode perceber |
| **Torção** | O que inverte o esperado? | Perder é vencer |
| **Tema** | Onde e com quem? | Rei mimado, corte medieval |

Preencha com o que o usuário já disse e pergunte **uma** coisa, só se faltar o verbo ou a tensão. Se ele ainda não tem ideia, vá para "Sem ideia nenhuma".

Escreva em uma linha: *"Você [verbo] para [objetivo], mas [tensão]."* Confirme que é isso.

## 2. Procurar

Busque pela **mecânica**, não pelo título. Quem fez igual deu outro nome e outro tema.

**Monte de 6 a 10 termos em inglês**, misturando:
- verbo e torção sem o tema: `lose on purpose`, `throw the match`, `let them win`
- tensão: `without getting caught`, `pretend to be bad`
- tema com verbo: `let the king win`, `royal jester game`
- como alguém reclamaria ou contaria: `game where you have to lose`
- em português, 2 termos, para achar os daqui

**Passe o script** nas fontes que aceitam consulta:

```bash
uv run scripts/buscar_jogos.py "lose on purpose" "let the king win" "pretend to lose" --saida docs/design/pesquisa-ideia.json
```

Sem terminal ou sem internet no terminal, pule o script e faça as mesmas buscas pela web.

Ele procura na Steam (lançados **e** em breve), no GitHub e na App Store, junta repetidos e mostra data, avaliações, atividade e link. A busca da Steam olha quase só o **nome**: por isso a web é obrigatória.

**Depois, na web**, um a um. A lista completa e o jeito de buscar cada um estão em `references/fontes.md`:

| Onde | O que só aparece ali |
|---|---|
| itch.io e game jams (GMTK, Ludum Dare) | A sua mecânica, feita em 48 horas por alguém |
| Steam, etiquetas e "em breve" | Concorrente que ainda não saiu |
| Google Play e consoles | Versão de celular que você não conhece |
| Reddit, YouTube, X, Kickstarter | Jogo em desenvolvimento, mostrado antes de ter página |
| GitHub | Código aberto e protótipo abandonado |
| Jogos de tabuleiro, Flash antigo, minijogos dentro de jogos maiores | A origem da mecânica |

**Quando parar:** dois termos novos seguidos que só trazem o que você já viu. No máximo umas 20 buscas. Anote cada uma, inclusive as que deram vazio.

**Falhou não é vazio.** Fonte que deu erro vai para "Não consegui olhar", nunca para "não existe".

## 3. Comparar

Abra a página de cada candidato. Nome parecido não basta, e descrição de busca engana. Marque o que coincide:

| Jogo | Situação | Verbo | Objetivo | Tensão | Torção | Tema | Link |
|---|---|---|---|---|---|---|---|

| Coincide | É | O que fazer |
|---|---|---|
| Verbo, objetivo, tensão e torção | **Igual** | Mude uma das quatro, ou desista já |
| Verbo e torção | **Parente próximo** | Jogue. Responda por que alguém pagaria pelo seu |
| Só verbo, ou só torção | **Vizinho** | Estude e aproveite |
| Só tema | **Coincidência** | Ignore, mas confira o nome |

**Situação de cada um:** lançado; em breve; em desenvolvimento e ativo (novidade nos últimos 6 meses); parado; protótipo de jam. Parado há anos também é resposta: descubra **por que** parou.

**Nos dois mais próximos, leia as avaliações:** o que elogiam, do que reclamam e o que pedem. As reclamações repetidas são a sua oportunidade.

**Tamanho do interesse:** número de avaliações na Steam dá ideia de vendas, com erro grande (cada fonte usa um multiplicador, de 30 a 80). Use para comparar jogos entre si, não para prever dinheiro. Procure também os que **fracassaram**: só olhar os famosos engana.

## 4. Dar o veredito

Um destes, com as provas:

- **Já existe igual:** [jogo, link]. 
- **Existe parente próximo:** [jogo]. A diferença é ___.
- **Não achei igual em N buscas, em X fontes.** Mais próximos: ___.

**Nunca escreva "ninguém fez" ou "é inédito".** Você não viu tudo. Diga o que não conseguiu olhar.

Diga também, sem rodeio: a ideia é um **jogo** ou uma **piada de uma vez só**? O que se faz de diferente no minuto 20? Se não há resposta, esse é o problema a resolver, e não a originalidade.

## 5. Construir

Com o que a pesquisa mostrou, escreva **três versões** da ideia, de verdade diferentes:

1. **A mais simples:** o menor jogo que ainda tem a torção.
2. **A mais diferente:** troca a parte que mais coincide com os vizinhos.
3. **A que responde à reclamação** mais repetida do parente próximo.

Para trocar uma parte, tente: inverter o papel, trocar quem sabe da informação, pôr uma segunda pessoa, tirar o recurso principal, mudar a escala (um quarto, um reino), juntar com o verbo de outro gênero.

Para cada versão: a frase, a dúvida que a mata, o protótipo que responde a essa dúvida, quantos dias leva. **Recomende uma** e diga por quê.

O usuário escolhe. Ideia é gosto: se ele quer a mais arriscada, ajude nela, com o risco dito uma vez.

## Sem ideia nenhuma

Não peça "que tipo de jogo você quer". Pergunte por três coisas que ele conhece bem ou que o irritam, e que tempo tem. Gere dez frases no formato do passo 1 variando a **torção**, corte as que são só tema, mostre cinco. Escolhida uma, faça os passos 2 a 5. Não gaste pesquisa nas dez.

## Entrega: `docs/design/ideia.md`

Sem projeto aberto, entregue o mesmo texto na conversa, e em arquivo se o usuário quiser guardar.

```markdown
# Ideia: [nome provisório]
Frase: Você ___ para ___, mas ___.
Pesquisado em: [data]
## Partes
Verbo: / Objetivo: / Tensão: / Torção: / Tema:
## O que já existe
| Jogo | Situação | O que coincide | Diferença | Avaliações | Link |
## O que se aprende com eles
Elogiam: / Reclamam: / Por que os parados pararam:
## Veredito
## Versões
| Versão | Frase | Dúvida que mata | Protótipo | Dias |
Escolhida: / Por quê:
## Buscas feitas
| Termo | Onde | Resultado |
## Não consegui olhar
```

Na trilha rápida, a mesma coisa em meia página.

## Conferir

- [ ] Pelo menos metade dos termos não cita o tema
- [ ] Todo jogo da tabela teve a página aberta e tem link que funciona
- [ ] Procurei em desenvolvimento, não só lançados
- [ ] O veredito diz quantas buscas e o que ficou de fora
- [ ] O nome provisório não é de outro jogo

## Armadilhas

- **Parar no primeiro "não achei nada".** Quase sempre o termo é que está ruim.
- **Confirmar o que o usuário quer ouvir.** Achou igual? Diga na primeira linha.
- **Confundir originalidade com qualidade.** Quase todo jogo querido tem parentes. A pergunta é se o seu dá um motivo para existir.
- **Copiar.** Mecânica se aproveita; nome, arte, texto, fase e código, não. Repositório sem licença no GitHub não pode ser usado, mesmo público.

## Depois

`gd-conceito` (pilares e público), `gd-loop-mecanicas`, `gd-escopo-producao`. Parceira: `prototype-fast`.
