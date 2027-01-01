# O que mudou

Cada versão publicada tem um trecho aqui. O GitHub Actions usa esse trecho na página da versão.

## 1.9.1 (2027-01-01)

- **Corrigido: tempo limite ignorado no OpenCode 1.x.** Em projetos com o `opencode.json` no formato da versão 2, o OpenCode 1.x descartava o tempo que o instalador escrevia, e as ferramentas demoradas do MeshMind ainda paravam em 1 minuto.

## 1.9.0 (2027-01-01)

O MeshMind 0.5.0 em todo o fluxo: da ficha do personagem à declaração na loja.

- **Skill parceira nova, `meshmind-character`:** personagens e criaturas de qualquer animal, estilo e engine, com esqueleto, rosto que fala e pisca, roupa que troca, pelo, animação e partes que se movem, como porta e roda. O conjunto agora pede o MeshMind 0.5.0 ou mais novo.
- **O caminho inteiro em uma página,** `art-tools-3d/references/meshmind.md`: que skill serve para cada peça, o que fazer em cada etapa, qual agente faz e qual confere, o que os documentos do jogo já respondem e o que volta para eles. Direção de arte, animação, importação, tarefas, etapas, loja e os dois agentes de arte apontam para lá.
- **Personagem vira várias tarefas,** do corpo parado à roupa, cada uma aprovada antes da próxima.
- **`generative_3d` na configuração:** `ask`, `no`, `rig` (só esqueleto e movimento) ou `yes`. Um hook faz valer a decisão, e outro impede abrir dois modelos de IA ao mesmo tempo na placa de vídeo.
- **Licença conferida.** O `check_model.py` lê o registro de origem que o MeshMind grava, recusa modelo sem licença para vender e avisa de CC BY e de Mixamo. Com `--origins`, lista tudo para os créditos e diz o que declarar de IA na loja.
- **Câmera e entrega:** a distância em que cada versão de longe entra é medida com a câmera do jogo, e a pasta de entrega do MeshMind traz um documento que o programador lê para importar.
- **Roupa, molas e versões de longe** de personagem, explicadas na Unity e na Unreal.
- **Corrigido: ferramenta demorada parava no meio.** No OpenCode 1.x, a configuração que o instalador escrevia cortava qualquer ferramenta em 1 minuto; no Antigravity, valia o padrão de 3. Agora o MeshMind tem 1 hora, e o ArtCraft, 10 minutos.
- **Lembrete novo** para arquivos de modelo, que a IA também não edita mais como texto.

## 1.8.0 (2026-12-31)

Doze skills novas, para cobrir o que faltava entre a ideia e o fim de um jogo. São 97.

- **`store-mobile`** e **`gd-mobile`**: publicar no Google Play e na App Store, com o calendário de trás para frente, e desenhar para toque, sessão curta e aparelho fraco.
- **`game-business`**: contrato, publicadora, empresa no Brasil, registro e classificação indicativa. O `cost.py` diz quanto o jogo custa e quantas cópias pagam a conta, com e sem as suas horas.
- **`game-teamwork`**: backup que foi testado, duas pessoas na mesma cena, conflito na Unity e na Unreal, e a build automática pronta para copiar (`unity-ci.yml`).
- **`art-animation-3d`**: a lista de animações que o jogo precisa, de onde vêm, quanto dura cada parte de um golpe e como julgar. Não modela nem anima.
- **`game-debug-tools`**: menu escondido para pular fase, dar dinheiro e criar inimigo. O `DebugMenu.cs` some da build final.
- **`game-platforms`**: navegador, Mac, Linux, Steam Deck e consoles: se vale a pena e o que cada um pede.
- **`game-live`**: ranking, desafio diário, eventos e temporadas, começando pelo que não custa nada manter.
- **`game-mods`**: mods e fases feitas por jogadores, com a segurança que a Steam recomenda.
- **`game-closing`**: encerrar, cancelar ou pausar, com aviso, versão que funciona sem servidor e lições.
- **`art-tools-3d`**: os programas grátis para o 3D, com TextureCraft e MaterialCraft, do ArtCraft, testados por comando e por MCP. O `textures.py` leva as cores aprovadas do jogo para o Krita e veste modelos prontos nos estados novo, usado e destruído, já no formato da Unity ou da Unreal. Não modela.
- **`[art]` na configuração**: os programas de arte do projeto, a pasta dos originais e a paleta. A IA pergunta uma vez e anota.
- **`game-prototypes`**: todos os protótipos com pergunta e estado, inclusive "substituído por", e a tabela que leva números, regras e problemas do protótipo aprovado para as tarefas do jogo. O `project.py prototypes` lista, e o status avisa em qualquer fase.
- **MeshMind entre os parceiros**: cinco skills de mateus-fraga que modelam peças 3D com o Blender 5.2, da ficha ao arquivo para a engine. Só entra da versão 0.4.1 em diante. Com elas, o conjunto vai da ideia ao carro pintado dentro do jogo.
- **O instalador liga os servidores MCP** do MeshMind e do ArtCraft no Claude Code, no OpenCode e no Antigravity, e diz o que falta no computador. O que você já tinha não muda. `[mcp]` na configuração escolhe quais, e `--sem-mcp` deixa de fora.
- **A busca de skills acerta mais.** Pedidos como "publicar no google play", "backup do projeto" e "classificação indicativa" caíam em outra skill ou em nada. Agora estão no teste, nas duas engines.
- **Prazos da Steam corrigidos:** 21 dias entre a taxa e o lançamento, e não 30; imposto conferido em até 30 dias; e a build enviada 30 dias antes, porque a revisão chegou a 12 dias úteis.
- **O status avisa da página da loja** quando a arte já está decidida, porque ela abre meses antes de o jogo ficar pronto. E não dá um projeto por encerrado com tarefa aberta.
- **Trechos novos em skills que já existiam:** primeiros passos para quem vem de Java ou C# (`game-tools`), acesso antecipado e DLC (`game-release`), e variedade de PCs no plano de testes.
- **Conferido por dez agentes:** cinco pesquisaram cada assunto na fonte, dois usaram as skills em pedidos inventados um procurou o que faltava no conjunto e dois conferiram os consertos.

## 1.7.0 (2026-12-31)

- **A lista de sons sai das cenas.** O `audio.py create` junta o que os roteiros e os storyboards pedem em `docs/design/audio/sounds.csv`, diz em que cenas cada som aparece e aponta os que talvez sejam o mesmo. O `check` acusa som fora da lista, licença que não serve para vender, variação ou arquivo que falta. O `credits` escreve os créditos e o que declarar de IA na loja.
- **Som medido.** `audio.py measure` diz duração, volume, pico, silêncio no começo e se a repetição estala, e desenha cada som em uma folha para a IA comparar. Quem ouve e aprova é sempre uma pessoa.
- **Skill nova `audio-tools`:** fazer e editar som e música sem IA, com SoundCraft e LoopCraft, os programas de som do ArtCraft, por comando ou MCP. Traz um guia de como cada tipo de som é construído (veículo, cabo, tiro, impacto, máquina, interface, rádio) e o `starters.py`, que faz vento, chuva, grilos, motor, explosão, impactos, interface e voz de rádio, como rascunho para mudar.
- **Skill nova `audio-ambience`:** o som de fundo como sistema, e não como um arquivo que se repete: camadas, sons ao acaso, hora, clima, perigo, câmera de cima, passos na Unity e na Unreal, e o que soa em cada lugar do Brasil, com o que foi confirmado.
- **Guias de bibliotecas grátis,** de som e de imagem (texturas, modelos, ícones e fotos), para jogo vendido, site por site, com fontes brasileiras.
- **Skill nova `audio-generation`:** gerador de IA só depois que você decide. Compara ElevenLabs, Suno, Stable Audio, ACE-Step e o ArtCraft, com licença por plano, custo, registro e declaração na Steam.
- **`audio.generative` na configuração:** `ask`, `no`, `effects` ou `yes`. Com os dois últimos, o instalador traz três skills oficiais da ElevenLabs.
- **Coluna `Music`** nos roteiros e storyboards, e um lembrete novo para arquivos de som. Os agentes de arte e de testes agora sabem cuidar de som.

## 1.6.0 (2026-12-30)

- **História dividida por episódio.** Campanha longa ganha `episodes/E1/`, com cenas, falas e índice próprios. `story.py episode` leva as cenas que já existem, e os conferidores juntam tudo: promessa que atravessa episódios passa a ser conferida. Serve também quando o jogador escolhe a ordem, ou o caminho dentro de um episódio: a conferência segue o caminho mais curto. História curta continua como estava.
- **Decisões em `docs/decisions.md`,** por assunto. O `STATUS.md`, lido sempre, fica pequeno. `docs.py tidy` leva as que já existem.
- **`docs.py split` divide um arquivo grande** com muitas partes iguais, sem a IA reescrever nada, e o `status` avisa quando vale a pena.
- **O índice agora é feito para a IA:** compacto, com as partes de dentro das seções grandes. Antes, um arquivo com muitas partes aparecia como uma seção só.
- **O `status` conhece o protótipo.** Ele lê o `BRIEF.md`, diz se falta o teste com pessoas e pede para comparar a pergunta do protótipo com a dúvida que mata o jogo.
- **Sugestões esperando você:** o `status` conta o que está marcado com (sugestão), e `docs.py pending` lista.
- **Busca de skills melhor,** com palavras do dia a dia em português. Quando não tem certeza, ela diz, e `route.py names` mostra todos os nomes para a IA escolher.
- **Fontes no pacote `cores`:** o instalador traz também a `typography` e a `font-maker`, inclusive para quem já tinha as de cores.
- **Regra para imagens:** opções ficam fora do git, e só a escolhida entra em `docs/`.
- **Quem faz não confere, também em falas, arte e protótipos.** A IA avisa antes se for fazer sozinha, o `work.py` registra quem fez e quem conferiu, e o `status` e um hook acusam o que ficou sem.
- **Skill nova `art-direction-3d`:** da sensação à imagem-alvo aprovada, com guias de câmera, luz e sombra, reflexos, texturas, contorno, efeitos e orçamento, e as fontes de cada um. O `screens.py` transforma uma tela do jogo em uma folha de teste.
- **Skill nova `art-ui-3d`:** a interface de um jogo 3D. O que fica na tela, barras e setas no mundo, menus com cena 3D, ícones feitos dos modelos, e como desenhar depois dos efeitos de imagem na Unity e na Unreal.
- **Skill nova `art-import-3d`:** o que pedir a quem faz o modelo, como importar e padronizar. O `check_model.py` mede arquivos GLB e glTF antes de entrarem.
- **Skill nova `game-systems-3d`:** a tecnologia do 3D que não tinha guia: veículos, posicionar em terreno, muitas unidades, água, vento, efeitos e destruição, com um mapa de qual skill cuida de cada assunto.
- **Skill nova `gd-plot-holes`:** caça furos de roteiro. Os fatos de cada cena vão para uma planilha, o `facts.py` acha as contradições, e um leitor por fio procura o que script não vê: motivo, saída fácil e história que briga com o jogo.
- **Oito skills para o que faltava:** `gd-genres` (o que cada tipo de jogo pede), `game-systems-common` (salvar, opções, pausa, inventário, missões), `audio-direction`, `gd-accessibility`, `game-localization`, `gd-multiplayer`, `game-marketing` e `game-telemetry`. A `gd-economy` ganhou um guia de preço e leis, com a proibição de caixa de recompensa em jogo para menores no Brasil, e a `game-systems-3d`, um de física e personagem.
- **O que o OUltimoPedagio mostrou:** `docs.py pending` acha também "a aprovar", "proposta" e "à espera da aprovação", e pula o histórico. O `status` acusa ligação para arquivo que não existe e não manda mais voltar ao resumo quando as cenas estão prontas. O `story.py episode` refaz os caminhos ao mover as cenas e avisa de tabela de promessas com outro título. Fato que só se revela mais tarde tem a coluna `Revealed in`. Achado das skills agora é `K01`, para não confundir com fato e furo.
- **Dois agentes novos para a arte:** `game-artist` faz e `game-art-reviewer` olha sem ter feito. Antes, quem fazia era o programador e quem olhava era o revisor de código. O `status` e o hook `team` agora também acusam arte sem conferência.
- **Quatro lembretes novos:** arte, mapas, shaders e telas em UI Toolkit. **Um hook novo, `size`:** pergunta antes de pôr no git um arquivo de mais de 50 MB fora do LFS.
- **Os agentes têm nome** na conversa, em `[agents]` do `config.toml`. Dá para trocar.
- **Protótipo de mapas e terrenos** em `gd-level-design`: sete etapas, do papel ao mapa pronto, com medidas para jogo visto de cima e mapas de lugares reais.
- **Cores e fontes ligadas:** as skills de arte e de interface dizem quando chamar cada skill de cor e de fonte, e com que comando.
- **Revisão das skills de 3D e de 2D**, com 36 achados de revisores independentes. Entre eles: luz pré-calculada na Unreal, upscaling na Unity antes da 6.7, câmera de estratégia, luz de verdade em 2D, tamanhos de letra e PSD na Unity.
- `sheet.py` aceita `*.png` no Windows e confere as cores pela paleta (`--palette`). `level2d.py` não conta mais a moeda pega num pulo que mata, e reprova o caminho obrigatório que exige 80% do pulo.
- **`docs/skills-feedback.md`:** um lugar para anotar o que não funcionou nas skills.
- **Lembretes por tipo de arquivo** para Claude Code, Antigravity e OpenCode: código, testes, cenas, pacotes, documentos e história.
- **Proteção de arquivos.** A IA não edita `.meta`, `.uasset`, pastas geradas nem senhas, e pergunta antes de mexer em cena ou prefab pelo texto.
- **Hooks, já ligados:** contar em que pé está o jogo ao abrir, impedir subagente de descartar trabalho, perguntar antes de publicar, conferir a história e o plano no fim, e manter o índice em dia. O instalador avisa antes de pôr. [Como desligar](docs/automation.md).
- **OpenCode com hooks,** por um plugin que o instalador põe.
- **Correções:** o índice não perde mais os resumos quando a pasta passa de 6 arquivos; o passo da história aparece em qualquer fase, e `Step:` aceita português. O jogo pode ficar em uma subpasta, como `jogo/`.

## 1.5.0 (2026-12-30)

- **História em detalhe, cena por cena.** A `gd-scene-script` (nova) escreve a trama, o que o jogador faz, o som, o mapa visto de cima e o que acontece se ele falhar, ficar parado, explorar, sair, pular ou carregar o save.
- **Fichas de personagens e do mundo** na `gd-story-bible` (nova), com o que nunca acontece ali e quem sabe o quê.
- **Storyboard** na `gd-storyboard` (nova): quadros com esboço simples em 2D, câmera, falas, som e duração. Sem imagem gerada por IA e sem 3D.
- **Tudo em uma página para folhear.** O script `book.py` junta história, fichas, cenas, falas e quadros, desenha a curva de tensão e toca o storyboard no tempo certo. Ele também acusa o que se contradiz entre os arquivos.
- **Nome do jogo e dos personagens, e descrições,** na `gd-naming` (nova): muitos candidatos, conferência nas lojas e nas marcas, e teste com pessoas.
- **Índice da pasta `docs/`.** O `docs.py` escreve o `INDEX.md` com o tamanho, o assunto e as seções de cada arquivo, e lê só a seção pedida. O `status` refaz o índice sozinho.
- **As skills de história conversam com as outras.** As tarefas e os testes saem do roteiro de cada cena, a arte lê a aparência nas fichas e as lojas usam os textos do `naming.md`. Um teste confere que cada arquivo tem quem escreve e quem lê.
- **O orquestrador respeita a ordem.** O `status` diz em que passo a história está e o que falta, e cada tarefa tem `depends:`: ele não sugere uma antes das que ela espera.
- **Correção:** na trilha completa, o `status` pedia sempre o documento de arquitetura, mesmo pronto, e não saía dali.
- **Site do projeto,** com um exemplo que toca na página, uma cena do pedido à tarefa pronta, e um pedido de exemplo para cada skill. Ele é feito por `tools/site.py` com o que está no repositório, e um teste acusa quando fica velho.
- **Endereço novo:** o repositório agora é `SawCunha/game-production-skills`, e o das cores, `SawCunha/color-and-type`. Os endereços antigos redirecionam, e quem já instalou não precisa mudar nada.
- A história passa a ter uma pasta própria, `docs/design/story/`. Projeto de antes continua funcionando; `docs.py tidy` leva os arquivos para lá.

## 1.4.1 (2026-12-30)

- **O instalador traz as skills de cores.** O pacote novo `cores` vem do [color-and-type](https://github.com/SawCunha/color-and-type), sempre na última versão publicada. Para deixar de fora: `--pular cores`.
- A `art-direction-2d` oferece 3 combinações pela `color-palette` e monta a aprovada com a `color-game`. A iluminação e a interface também apontam para elas.
- A maestro e a busca acham as skills de cores, em português ou inglês.
- Se elas já foram instaladas à parte no projeto, o instalador não mexe nelas.
- A publicação não espera mais o teste do macOS, que roda à parte.

## 1.4.0 (2026-12-30)

- **Criação de história refeita**, no processo que cinema, TV e jogos usam: conversa, várias opções, sinopse com o final, personagens, cenas e só então falas. Você escolhe e aprova em cada passo.
- **Três ou quatro escritores trabalham ao mesmo tempo, sem ver um ao outro**, no subagente novo `game-writer`. As opções saem diferentes de verdade.
- **Skill nova `gd-validate-story`:** o script confere, o subagente novo `game-story-editor` lê sem ter escrito, e pessoas contam a história de volta. A IA acha defeito, mas não aprova a história sozinha.
- **Skill nova `gd-validate-idea`:** testes baratos, com o limite para seguir, mudar ou parar escrito antes. Serve para jogo e para premissa de história.
- **Skill nova `gd-dialogue`:** voz de cada personagem e falas em uma tabela com id fixo, pronta para traduzir, gravar e importar.
- Script `story.py`: acha cena em que nada muda, "e então", promessa não paga e virada com menos de três pistas.
- Script `lines.py`: acha id repetido ou trocado, texto que não cabe na legenda e fala que mudou depois de traduzida. Exporta para a Unity e a Unreal.
- `gd-narrative` não repete mais a ficha de personagem e ganhou os formatos de escolha, com o custo de cada um.
- Cada skill nova traz as fontes, dizendo o que foi medido, o que é prática e o que não deu para confirmar.

## 1.3.2 (2026-12-30)

- **O projeto agora se apresenta como `game-maestro`.** Os endereços ainda usam `skills-jogo`, que continua valendo quando o repositório mudar de nome.
- **README novo**, que cabe em uma leitura: o que é, instalar, o que pedir e como funciona. Os detalhes foram para guias em `docs/`, um por assunto.

## 1.3.1 (2026-12-30)

- **Menos teste repetido.** O script novo `testruns.py` guarda com quais arquivos cada teste passou. Sem mudança, pula; o rápido roda a cada onda; o demorado, uma vez por dia (`team.slow_tests_days`), no fim da entrega e antes de publicar.
- **Demorado é todo teste que roda o jogo, a interface ou uma tela.** Nos automáticos, o script lê o relatório da Unity ou da Unreal, guarda o tempo de cada teste e aponta os que estão no grupo errado, pela mediana das últimas 5 vezes.
- A rodada seguinte repete o que falhou e só os casos básicos rápidos. Jogar até o fim volta depois de um defeito grave ou em rodada `release`.
- Revisor e testador não rodam de novo o que já passou nos mesmos arquivos.
- **Planejamento ligado ao teste.** Criar o plano de testes virou um passo da `game-milestones`, e o `status` pede por ele quando a versão tem 3 tarefas ou mais.
- O plano de testes diz se cada teste é rápido, o que ele cobre e de qual tarefa é. O `plan.py` recusa o plano da tarefa que deixa um teste dela de fora. Planos da 1.3.0 continuam valendo.

## 1.3.0 (2026-12-29)

- **Rodadas de teste com o jogo rodando**, na skill nova `game-test-rounds`. A IA joga os casos de regra, você joga os de sensação, cada falha vira uma correção e a rodada seguinte repete o que falhou, até uma passar.
- **Usar as skills virou obrigatório.** O plano sem skill escolhida, com `none` sem motivo ou com nome que não existe não passa, e um pacote só fica pronto com a skill anotada em `used`. No Claude Code, a skill de qualidade da linguagem e a de rodadas já entram no contexto do subagente.
- A maestro cita todas as skills, e a busca acha melhor maquete, fase, mudança de rumo e publicação.
- **Plano de testes da versão**, em `test-plan.md`: a IA pesquisa os padrões do projeto, da engine e do gênero, e cada teste diz quem executa, quando e onde fica anotado. O `rounds.py check-plan` recusa teste sem dono.
- **Painel de anotações para a Unity:** F8 com o jogo rodando, no editor ou em um Development Build, cria a ficha da correção em `docs/`, com imagem, cena, commit e erros do log. Instala com `panel.py`, só se você pedir.
- **Subagente novo `game-tester`** (Sonnet, esforço alto): testa no editor aberto, anota a prova e não conserta nada.
- **Script `rounds.py`:** traz os critérios do plano, recusa "ok" como prova, não deixa abrir a rodada seguinte com defeito grave aberto e só fecha a que passou.
- O `project.py status` mostra as rodadas e o próximo passo delas. Antes de publicar, ele pede uma rodada `release` no jogo gerado.
- Configuração nova: `team.test_rounds`, quantas rodadas seguidas sem passar antes de parar e perguntar. O padrão é 3.
- As imagens e registros dos testes ficam em `.skills-jogo/evidence/`, fora do git.

## 1.2.1 (2026-12-29)

- **O instalador usa sempre a última versão publicada**, mesmo rodando de um clone. Antes, do clone, ele instalava os arquivos do repositório.
- O `install.sh` e o `install.ps1` vêm na página da versão, e os comandos do README apontam para lá.
- Funciona com o repositório privado, pelo login do GitHub CLI (`gh`).
- **As skills de outros autores vêm na última versão publicada por eles.** Quem não publica versões vem no estado atual. Se a nova falhar, entra a conferida. Para só usar as conferidas: `partners = "checked"`.
- **Travamentos na Unreal**, em `code-quality-cpp`: onde fica o relatório, como ler a pilha, corrupção de memória e defeito só no Shipping.
- **Defeito que só aparece no jogo gerado da Unity**, em `code-quality-csharp`: código removido pelo IL2CPP, `link.xml`, plugin nativo e símbolos.
- **Nova skill `graphics-raytracing`**, para Unity e Unreal: qual efeito ligar, custo, ruído, limites por plataforma e o que oferecer a quem não tem a placa. Traz uma referência por fabricante (NVIDIA, AMD, Intel, Apple, Qualcomm e Arm), usada também pelas outras skills de gráficos.
- **Parceiras oficiais da NVIDIA**, na Unreal: medir o custo de GPU (`ue-profile-gpu`, `ue-run`) e pôr DLSS e Reflex no código da engine.
- **Outras novas parceiras:** duas skills da Microsoft para ler travamentos com o WinDbg e uma da JetBrains para depurar a Unreal pelo Rider.
- Para experimentar mudanças do clone: `SKILLS_JOGO_VERSAO=local`.

## 1.2.0 (2026-12-29)

- **Desenvolvimento sempre com subagentes.** Quatro papéis, com o modelo certo para cada um: `game-researcher` (Haiku), `game-planner` (Opus), `game-programmer` e `game-reviewer` (Sonnet, esforço alto).
- **Plano detalhado em arquivo** antes do código: o que vai ser desenvolvido, como será, como será testado e o critério de aceite, dividido em pacotes.
- **Trabalho em paralelo.** O `plan.py` confere o plano e mostra quais pacotes podem ser feitos ao mesmo tempo, sem dois no mesmo arquivo.
- **As 60 skills e os 4 subagentes reescritos em inglês**, seguindo o guia de autoria da Anthropic. Eles respondem e escrevem os documentos no seu idioma.
- **Nomes das skills em inglês**, como `gd-idea` e `game-task`. Rodar o instalador de novo tira as antigas, e a busca aceita os nomes velhos que ficaram nas fichas. No Claude Code, o plugin se chama `game`.
- **Configuração do projeto no estilo do BMAD**, em `.skills-jogo/config.toml` e `config.user.toml`: idioma do raciocínio, das respostas, dos documentos e do código, tamanho da resposta, quanto código mostrar e tamanho da equipe. O padrão é pensar em inglês, responder em português e escrever código, comentários, testes e diagramas em inglês.
- **Cada tarefa é uma funcionalidade só, pequena e testável.** O `plan.py` recusa plano com mais de 3 pacotes ou 10 critérios de aceite, e pedido grande vira várias tarefas.
- O texto do jogo segue os idiomas do próprio jogo, e as mensagens de commit são em inglês.
- **Uma pasta por versão** em `docs/versions/`. Só a atual é lida; `project.py search` procura nas anteriores quando precisa. `project.py version` fecha uma e abre outra.
- **Pastas, arquivos, chaves e estados de `docs/` em inglês**, com o texto no idioma da configuração. `project.py migrate` converte projetos da 1.0.0.
- Os scripts, comandos e arquivos do conjunto também têm nomes em inglês, como `install.sh` e `project.py`.
- O `status` junta avisos repetidos e avisa quando um arquivo lido toda hora passa de 200 linhas.
- O planejador inclui um diagrama Mermaid quando a tarefa cria um sistema ou muda um fluxo.
- **Lista de skills 4 vezes menor.** O instalador encurta as descrições e deixa de fora as skills da outra engine. Todas continuam chamáveis pelo nome.
- **Nova parceira: `ponytail`**, para escrever só o código necessário. O planejador, o programador e o revisor a chamam pelo nome.
- A pesquisa sempre pergunta o que o projeto, a engine ou um pacote instalado já tem.
- README com um gráfico do fluxo para cada situação: projeto do zero, projeto que já existe, melhoria e correção de bug.
- A busca de skills entende português e inglês. Corrigido: ela apontava para as skills do Pixelorama pelo nome antigo.
- Novo `test_skills.py`, que confere as skills contra esse padrão a cada mudança.
- O instalador põe os subagentes no Claude Code, no OpenCode e no Antigravity.
- Versões publicadas pelo GitHub Actions, com os pacotes prontos para baixar. O instalador usa a última versão publicada.

## 1.1.0 (2026-12-28)

- Instalação com um comando, sem clonar, para Claude Code, OpenCode e Antigravity.
- Todas as skills, inclusive as de outros autores, na pasta padrão de cada agente.
- O instalador mostra as skills de outros autores antes de baixar e deixa escolher.
- Novos `--conferir` e `--remover`. Rodar de novo atualiza e mantém as escolhas.
- Instalação como plugin do Claude Code.

## 1.0.0 (2026-12-28)

- Primeiro conjunto, com 60 skills.
