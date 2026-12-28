# Pesquisa: arquitetura de jogo

## Decisões típicas

| Decisão | Unity | Unreal | Cara de mudar porque |
|---|---|---|---|
| Visual | URP ou HDRP | Lumen, Lumen Lite ou baked | Materiais e luz de todas as fases |
| Linguagem | C#, com grafo em partes | Blueprint, C++ ou os dois | Quem consegue mexer |
| Dados | ScriptableObject | Data Table e Data Asset | Todo sistema lê dali |
| Comunicação | Evento C# ou canal em asset | Event Dispatcher, Interface | Espalha pelo código |
| Muitos objetos | Object pooling | Pooling, Mass para multidões | Muda como tudo nasce e morre |
| Salvamento | Arquivo versionado | SaveGame | Progresso de quem já joga |
| Rede | Definida no início ou nunca | Definida no início ou nunca | Toca em toda regra |

## Como funciona
Uma regra ajuda a escolher: quanto mais arquivos uma decisão toca, mais cedo ela deve ser tomada. O resto pode esperar a informação aparecer.

## Como é aplicado
Exemplo de sistemas de um tower defense e quem conhece quem:

    Ondas ──► Inimigos ──► Rotas
    Torres ──► Inimigos
    Economia ◄── (evento) Inimigo destruído
    Interface ◄── (evento) Economia, Ondas

A interface escuta e nunca manda nos sistemas. Assim ela pode ser refeita sem risco.

## O que se espera
- Uma tarefa nova diz em que sistema mexe sem discussão.
- A pior cena mede dentro da meta antes de haver arte.

## Fontes
- Boas práticas da Unity: https://docs.unity3d.com/6000.0/Documentation/Manual/best-practice-guides.html
- Dados na Unreal: https://dev.epicgames.com/documentation/unreal-engine/data-driven-gameplay-elements-in-unreal-engine
- A ideia de registrar decisões antes da produção também está no BMAD Game Dev Studio: https://github.com/bmad-code-org/bmad-module-game-dev-studio
- A tabela e a regra vêm de conhecimento geral de desenvolvimento de jogos, não de uma fonte única.
