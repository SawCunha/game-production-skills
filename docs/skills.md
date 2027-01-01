# As 97 skills

Você chama qualquer uma pelo nome, como `/gd-idea`. Em dúvida, a `game-maestro` escolhe.

[Voltar ao README](../README.md)

**Condução e processo**
- `game-maestro`: situação, próximo passo e skill certa
- `game-adopt`: analisa um projeto existente, inclusive vindo do BMAD, e o converte
- `game-tools`: prepara computador, editor e plugins
- `game-architecture`: base técnica e regras do código
- `game-milestones`: divide o plano em entregas e tarefas
- `game-task`: faz uma tarefa, do preparo à evidência
- `game-test-rounds`: plano de testes com dono, rodadas com o jogo rodando, até uma passar
- `game-fix`: conserta um defeito e evita que volte
- `game-change`: muda o rumo sem perder o fio
- `game-release`: prepara e publica uma versão
- `game-improve`: escolhe o que melhorar

**Código**
- `code-quality-csharp`, `code-quality-cpp`: convenção, revisão, análise automática, travamentos e defeito que só aparece no jogo empacotado
- `code-tests-unity`, `code-tests-unreal`: o que testar, qual tipo de teste e como rodar
- `code-performance`: meta em milissegundos, gargalo e comparação antes e depois
- `code-documentation`: comentário, README e registro de decisão

**VR e realidade aumentada**
- `xr-vr`: conforto, locomoção, texto, desempenho e teste sem o aparelho
- `xr-ar`: celular e headset com passthrough, superfície, âncora e privacidade da câmera

**Som e música**
- `audio-direction`: que som o jogo tem, a lista tirada das cenas, música que muda, licença e contrato
- `audio-ambience`: o som de fundo de cada lugar, que muda com a hora, o clima e o perigo, na Unity e na Unreal
- `audio-tools`: fazer e editar som e música sem IA, com guia por tipo de som, com SoundCraft, LoopCraft (do ArtCraft, por MCP) e ffmpeg
- `audio-generation`: gerador de IA só se você decidir: qual, licença, custo e o que declarar na loja

**Sistemas, público e dados**
- `game-systems-common`: salvar, opções, pausa e velocidade, inventário, missões e conquistas
- `gd-accessibility`: as opções que deixam mais gente jogar, e as etiquetas das lojas
- `game-localization`: traduzir o jogo, da chave ao teste na tela
- `gd-multiplayer`: se vale a pena, qual jeito, custo e teste com rede ruim
- `game-marketing`: página, trailer, demo, festivais, streamers e semana de lançamento
- `game-prototypes`: todos os protótipos, com pergunta, estado e o que levar para o jogo de verdade
- `game-debug-tools`: menu escondido para pular fase, dar dinheiro e criar inimigo, que não vai para o jogador
- `game-telemetry`: o que medir, erros dos jogadores, consentimento e LGPD

**Lojas**
- `store-steam`, `store-epic`, `store-xbox`: cadastro, prazos, página, envio e revisão de cada uma
- `store-mobile`: Google Play e App Store, com os 12 testadores por 14 dias e o calendário

**Celular e outras plataformas**
- `gd-mobile`: jogo bom de jogar no toque, em sessão curta, no aparelho fraco
- `game-platforms`: navegador, Mac, Linux, Steam Deck e consoles: se vale a pena e o que cada um pede

**Dinheiro, equipe e vida do jogo**
- `game-business`: quanto custa, quantas cópias pagam, contrato, publicadora, empresa no Brasil e classificação indicativa
- `game-teamwork`: backup testado, duas pessoas na mesma cena, conflito e build automática
- `game-live`: ranking, desafio diário, eventos e temporadas que a equipe consegue manter
- `game-mods`: mods e fases feitas por jogadores, com segurança
- `game-closing`: encerrar, cancelar ou pausar bem

**3D**
- `art-direction-3d`: o visual de um jogo 3D: câmera, luz, sombra, reflexo, textura, contorno, cor, efeitos e orçamento
- `art-animation-3d`: a lista de animações, de onde vêm, o peso do golpe e o pé que não desliza
- `art-tools-3d`: quem faz o modelo (biblioteca, MeshMind ou artista), o caminho do MeshMind da ideia à loja, TextureCraft, MaterialCraft, Material Maker e Krita, com as cores do jogo, e o `textures.py`, que pinta tinta, ferrugem e poeira em modelos prontos
- `art-import-3d`: modelos 3D que chegam: o que pedir ao artista, medir, importar e padronizar
- `art-ui-3d`: interface de jogo 3D: HUD, barras e setas no mundo, menus com cena e ícones feitos dos modelos
- `game-systems-3d`: a tecnologia do 3D: veículos, posicionar no terreno, muitas unidades, água, efeitos, destruição, física e personagem

**Arte 2D**, com programas grátis
- `art-direction-2d`: estilo, paleta, tamanhos e lista de peças
- `art-tools-2d`: Craft Apps do ArtCraft, Krita, Pixelorama, LDtk e outros
- `art-pixel`, `art-painting-2d`: sprite em pixels, arte pintada e vetor
- `art-animation-2d`: quadro a quadro e por peças
- `art-background-2d`, `art-ui-2d`: tiles, fundos, ícones e painéis
- `art-import-2d`: conferência, folha de sprites e importação

**Cores e fontes**, do pacote [`cores`](https://github.com/SawCunha/color-and-type), que o instalador traz junto
- `color-palette`: escolhe a combinação com você
- `color-game`: papéis, luz, sombra e arquivos para a engine
- `color-check`: contraste e daltonismo, em cores soltas ou em uma imagem da tela
- `color-site`: a página do jogo
- `typography`: escolhe as fontes com você, desenhadas lado a lado, e confere acentos e licença
- `font-maker`: cria uma fonte só do jogo
- Para deixar de fora: `--pular cores`

**História e fases 2D**
- `gd-story`: cria com você, de várias opções até a tabela de cenas
- `gd-plot-holes`: caça furos de roteiro: contradição, quem sabe demais, saída fácil e história que briga com o jogo
- `gd-validate-story`: diz se funciona, aponta clichê e testa com pessoas se entenderam
- `gd-story-bible`: fichas de personagens, lugares, regras do mundo e quem sabe o quê
- `gd-scene-script`: roteiro completo de cada cena, com mapa e o que acontece se o jogador falhar ou pular
- `gd-storyboard`: a cena em quadros, com esboço 2D, câmera, fala, som e tempo
- `gd-naming`: nome do jogo e dos personagens, e as descrições
- `gd-dialogue`: falas, legenda, tradução e gravação, em uma tabela que vai para a engine
- `gd-narrative`: escolhas, finais e cenário que conta
- `gd-levels-2d`: pulo, telas, segredos e simulador que diz se dá para terminar

**Gráficos**
- `graphics-upscaling`: DLSS, FSR, XeSS, TSR, STP, MetalFX e geração de quadros
- `graphics-raytracing`: o que vale ligar, custo, ruído, diferenças entre NVIDIA, AMD, Intel e outras placas, e alternativa para quem não tem
- `graphics-directx12`: Agility SDK, Shader Model 6.10, DXR 1.2, fim do engasgo de shader
- `graphics-vulkan`: Linux, Steam Deck, Android e recursos do Vulkan 1.4

**Game design**
- `gd-idea`: pesquisa se já existe algo parecido, em lojas, GitHub, jams e jogos em desenvolvimento, e constrói versões da ideia
- `gd-validate-idea`: testes baratos para decidir entre seguir, mudar e parar
- `gd-genres`: o que cada tipo de jogo pede: ação, corrida, estratégia, simulação, furtividade, terror, luta, esporte, mundo aberto, cooperativo
- `gd-concept`, `gd-core-loop`, `gd-scope`, `gd-balancing`, `gd-economy`, `gd-difficulty`, `gd-tutorial`, `gd-level-design`, `gd-playtest`

**Editor da Unity**
- `unity-editor-scene-prefabs`, `-blockout`, `-terrain`, `-camera`, `-lighting`, `-timeline`, `-ai-behavior`, `-visual-scripting`

**Editor da Unreal**
- `unreal-editor-blockout`, `-landscape`, `-pcg`, `-world`, `-sequencer`, `-lighting`, `-data`

## Como a maestro escolhe

O agente já vê o nome e a descrição de cada skill e pode chamar a certa sozinho. Você também: é só usar o nome.

Em dúvida, a maestro pergunta a um script, que lê os cabeçalhos no disco e responde em poucas linhas:

```bash
uv run .claude/skills/game-maestro/scripts/route.py search "salvar progresso" --engine unity
```

Ele devolve até 3 opções. A escolhida vai para `skills:` na ficha da tarefa, e a próxima conversa não procura de novo. A economia que mais pesa é sua: **uma tarefa por conversa**, porque o que foi lido fica no contexto até o fim.

## Scripts

Todos rodam com `uv run`. Só o `sheet.py` usa uma biblioteca (Pillow), que o uv baixa sozinho.

| Script | Faz |
|---|---|
| `game-maestro/scripts/project.py` | Cria fichas e mostra a situação |
| `game-maestro/scripts/docs.py` | Faz o índice de `docs/`, lê só a seção que importa e divide arquivo grande |
| `gd-plot-holes/scripts/facts.py` | Confere os fatos da história entre as cenas, em qualquer ordem que o jogador siga |
| `art-import-3d/scripts/check_model.py` | Mede um GLB ou glTF antes de importar: tamanho, pivô, triângulos, materiais, texturas |
| `art-direction-3d/scripts/screens.py` | Folha para julgar uma tela do jogo: cinza, borrada, em três tons, pequena e só a força da cor |
| `game-maestro/scripts/work.py` | Registra quem fez e quem conferiu falas, cenas, arte e protótipos |
| `game-maestro/scripts/hooks.py` | O que roda sozinho em cada conversa. [Como funciona](automation.md) |
| `game-maestro/scripts/plan.py` | Confere o plano e mostra o que pode ser feito ao mesmo tempo |
| `game-maestro/scripts/testruns.py` | Diz quais testes rodar agora e quais pular, lê os relatórios e lista os mais pesados |
| `game-maestro/scripts/rounds.py` | Cria e confere o plano de testes; cria, registra e fecha as rodadas |
| `game-test-rounds/scripts/panel.py` | Põe e tira o painel de anotações da Unity |
| `game-maestro/scripts/config.py` | Mostra e confere a configuração |
| `game-maestro/scripts/route.py` | Acha a skill certa |
| `game-adopt/scripts/adopt.py` | Analisa e converte um projeto |
| `game-tools/scripts/tools.py` | Mostra o que falta instalar |
| `gd-idea/scripts/search_games.py` | Procura jogos parecidos na Steam, no GitHub e na App Store |
| `gd-story/scripts/story.py` | Acha cena que não muda nada, promessa não paga e virada sem pista |
| `gd-story/scripts/book.py` | Confere a história inteira e monta a página para folhear |
| `gd-naming/scripts/names.py` | Aponta nomes que se confundem e descrições longas ou gastas |
| `gd-dialogue/scripts/lines.py` | Confere as falas e exporta para a Unity e a Unreal |
| `gd-levels-2d/scripts/level2d.py` | Mede o pulo e simula se a fase dá para terminar |
| `art-import-2d/scripts/sheet.py` | Confere sprite, monta folha e acha emenda em tile |
| `code-performance/scripts/compare_frames.py` | Compara tempo por quadro e acusa piora |
| `gd-balancing/scripts/cost_curve.py` | Aponta item forte ou fraco demais |
| `gd-economy/scripts/simulate_economy.py` | Simula sobra e falta de recursos |
| `gd-level-design/scripts/check_pacing.py` | Confere o ritmo de uma fase |
