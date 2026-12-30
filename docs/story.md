# Ideia e história

Como a IA ajuda a decidir se a ideia vale a pena, criar a história com você, validar e escrever as falas.

[Voltar ao README](../README.md)

```mermaid
flowchart TD
    I["Ideia<br>gd-idea"] --> V{"Vale a pena?<br>gd-validate-idea"}
    V -->|"Mudar"| I
    V -->|"Seguir"| B["Conversa: o que você já tem na cabeça<br>gd-story"]
    B --> O["3 ou 4 escritores, cada um sozinho<br>game-writer"]
    O --> E{"Você escolhe,<br>mistura ou recusa"}
    E -->|"Nenhuma"| O
    E -->|"Esta"| S["Sinopse com o final,<br>personagens e cenas"]
    S --> C["Script confere e um leitor<br>que não escreveu dá o veredito<br>gd-validate-story"]
    C -->|"Tem furo"| S
    C -->|"Passou"| P{"5 pessoas contam<br>a história de volta?"}
    P -->|"Não"| S
    P -->|"Sim"| R["Fichas do mundo e roteiro<br>completo de cada cena<br>gd-story-bible, gd-scene-script"]
    R --> F["Falas<br>gd-dialogue"]
    F --> Q["Storyboard das cenas especiais<br>gd-storyboard"]
    Q --> J["Página para folhear,<br>tradução, voz e engine"]
```

## Validar a ideia

**Diga:** "Vale a pena fazer esse jogo?" ou "Tenho três ideias. Qual eu faço?"

A IA pergunta qual é a dúvida que, se der errado, mata o projeto. Depois monta o teste mais barato para ela, com o limite escrito **antes**:

| Teste | Tempo |
|---|---|
| Contar em uma frase para 5 pessoas | 1 dia |
| Conversar sobre o que elas já jogam | 2 dias |
| Protótipo sem arte, só da dúvida | até 7 dias |
| Imagem ou 15 segundos ao lado de jogos parecidos | 1 dia |
| Página pública ou demo, só para vender | semanas |

No fim: seguir, mudar ou parar. Fica em `docs/design/idea-validation.md`.

## Criar a história

**Diga:** "Cria a história desse jogo comigo."

- **Primeiro ela pergunta o que você já imaginou.** Isso não muda. Quem vê a ideia da IA antes tende a ir atrás dela.
- **Depois vêm opções diferentes**, com o risco de cada uma. Você escolhe, mistura ou recusa todas.
- **Você aprova a sinopse e as cenas.** Se disser "decide você", ela decide e anota o motivo.
- **Serve para jogo com pouco texto**, como tower defense, e para campanha com missões secundárias.

Fica em `docs/design/story/story.md`.

## Validar a história

**Diga:** "Essa história está boa?" ou "Procura furo no roteiro."

| Camada | O que responde |
|---|---|
| Script | Falta algo, se contradiz ou ficou sem pagar? |
| Leitor que não escreveu | Está claro, coerente e com cara própria? |
| 5 pessoas | Entenderam? Quiseram continuar? |

A IA acha defeitos, mas **não aprova a história sozinha**: quando isso foi medido, a nota dela não bateu com a de especialistas. A última palavra é de quem joga e sua.

## Perguntas, agentes e arquivos

A IA pergunta antes de propor, para partir do que você já tem na cabeça. São no máximo três perguntas de uma vez, e depois você decide em quatro momentos: qual opção, a sinopse com o final, a lista de cenas e a trama de cada roteiro. Dizer "você decide" libera ela para seguir.

O texto é escrito por vários agentes ao mesmo tempo, e cada passo aprovado é salvo na hora em `docs/design/story/`. Se a conversa parar, a próxima continua dali.

| Arquivo | O que tem | Quem escreve |
|---|---|---|
| `story.md` | Conversa inicial, opções recusadas, sinopse, personagens, cenas em uma linha e promessas | 3 ou 4 escritores dão opções, você escolhe |
| `validation.md` | Furos achados e o que as pessoas entenderam | Um leitor que não escreveu |
| `bible.md` | Fichas de personagens, lugares e regras | Um escritor por personagem |
| `scenes/S1.md`... | O roteiro completo, um arquivo por cena | Um escritor por cena |
| `lines.csv` | Todas as falas, uma por linha, prontas para a engine | Um escritor por cena |
| `storyboards/S6.md`... | Os quadros, só das cenas especiais | Um escritor por cena |
| `storybook.html` | Tudo junto para você ler. A IA não abre este | Um script |

## História longa: uma pasta por episódio

Com mais de 10 cenas, ou contada em partes, como capítulos, regiões ou missões secundárias, cada parte ganha uma pasta:

```
docs/design/story/
├── story.md        a campanha: sinopse, personagens, promessas que atravessam episódios e a ordem deles
├── bible.md        o que aparece em mais de um episódio
└── episodes/E1/    episode.md, scenes/E1-S1.md..., storyboards/, lines.csv
```

**Diga:** "Divide a história por episódio." As cenas que já existem mudam de lugar sozinhas e ganham o nome novo (`S1` vira `E1-S1`). Os scripts continuam conferindo tudo junto: uma promessa plantada em um episódio e paga em outro é conferida, mesmo antes de o segundo ter cenas.

**O jogador escolhe a ordem?** Diga isso, e a tabela de episódios ganha uma coluna com o que vem antes de cada um: um, os dois ou qualquer um deles. O script passa a conferir pelo caminho mais curto e avisa quando alguém pode chegar a uma virada sem ter visto as pistas. Vale também para escolhas dentro de um episódio, em que a cena se divide em caminhos, e para um episódio que impede o outro. O que ele não acompanha são as opções de resposta dentro de uma fala.

A IA trabalha em um episódio por vez, e o `status` diz qual está aberto e o que falta nele.

## A história em detalhe

**Diga:** "Escreve o roteiro completo das cenas" ou "Faz o storyboard da cena 6."

- **Fichas:** passado, relações, jeito de falar e aparência de cada personagem, lugares, regras do mundo e o que nunca acontece ali.
- **Roteiro de cada cena, em três camadas:** a trama, o que o jogador faz e só então as falas. Diz o que acontece se ele falhar, ficar parado, explorar, sair, pular ou carregar o save. Cena jogada ganha um mapa visto de cima.
- **Storyboard só das cenas especiais,** com enquadramento, câmera, ação, falas, som e duração. Os desenhos são esboços simples em 2D, feitos por script: sem imagem gerada por IA e sem 3D.
- **Tudo em uma página:** `docs/design/story/storybook.html` abre no navegador, sem internet, com a curva de tensão, os mapas e um botão que toca o storyboard no tempo certo.

O script acusa o que se contradiz entre os arquivos: alguém que age sabendo o que ainda não descobriu, uma pessoa em dois lugares, o tempo que volta, uma fala que não cabe no quadro.

## Nome e descrição

**Diga:** "Me ajuda com o nome do jogo" ou "Escreve a descrição da Steam."

São pelo menos 60 candidatos por três métodos, uma lista curta, a procura por nomes iguais nas lojas e nas marcas, e um teste com 5 pessoas que só ouviram o nome. A IA nunca diz que um nome está livre: diz onde procurou e o que faltou. Isso não substitui um profissional de marcas.

## Escrever as falas

**Diga:** "Escreve as falas da fase 2."

As falas ficam em `docs/design/story/lines.csv`, que abre no Excel. Cada uma tem um id que nunca muda, quem fala, o texto e o contexto para o tradutor e o ator. Um script confere e exporta para a Unity e a Unreal.

## De onde veio

O processo junta práticas de cinema, TV, livros e jogos com estudos sobre história e sobre texto de IA. Cada skill tem uma lista de fontes que separa o que foi medido, o que é prática e o que não deu para confirmar. Os limites, como "4 de 5 pessoas", são pontos de partida deste conjunto.
