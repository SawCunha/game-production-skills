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
    P -->|"Sim"| F["Falas<br>gd-dialogue"]
    F --> J["Tradução, voz e engine"]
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

Fica em `docs/design/story.md`.

## Validar a história

**Diga:** "Essa história está boa?" ou "Procura furo no roteiro."

| Camada | O que responde |
|---|---|
| Script | Falta algo, se contradiz ou ficou sem pagar? |
| Leitor que não escreveu | Está claro, coerente e com cara própria? |
| 5 pessoas | Entenderam? Quiseram continuar? |

A IA acha defeitos, mas **não aprova a história sozinha**: quando isso foi medido, a nota dela não bateu com a de especialistas. A última palavra é de quem joga e sua.

## Escrever as falas

**Diga:** "Escreve as falas da fase 2."

As falas ficam em `docs/design/lines.csv`, que abre no Excel. Cada uma tem um id que nunca muda, quem fala, o texto e o contexto para o tradutor e o ator. Um script confere e exporta para a Unity e a Unreal.

## De onde veio

O processo junta práticas de cinema, TV, livros e jogos com estudos sobre história e sobre texto de IA. Cada skill tem uma lista de fontes que separa o que foi medido, o que é prática e o que não deu para confirmar. Os limites, como "4 de 5 pessoas", são pontos de partida deste conjunto.
