---
name: loja-epic
description: Conduz a publicação de um jogo na Epic Games Store, com Developer Portal, taxa, classificação IARC, ofertas, envio do build pelo BuildPatch Tool, sandboxes Dev, Stage e Live, conquistas, crossplay e revisão final. Use quando falarem em publicar na Epic, Epic Games Store, EGS, Dev Portal, BuildPatchTool, artifact, sandbox da Epic ou Epic First Run. Não use para a engine da Epic (skills unreal-editor), Steam (loja-steam) nem Xbox (loja-xbox).
---

# Publicar na Epic Games Store

**Objetivo único:** levar o jogo do cadastro no Developer Portal ao lançamento na Epic.

Serve para jogo de qualquer engine, não só Unreal.

## Antes, pesquise

Regras de 28/12/2026 em `references/regras.md`. A documentação da Epic abre só em navegador: se a leitura automática vier vazia, use um navegador.

## O que é seu e o que é do Claude

Conta, contratos, pagamento, dados fiscais e o clique final são **do usuário**. O segredo do cliente (`ClientSecret`) fica em variável de ambiente, nunca em arquivo do projeto nem na conversa.

## Duas regras que mudam o projeto

Descubra na fase de plano, não no lançamento:

1. **Multijogador em outras lojas de PC?** Na Epic, quem comprou lá tem de jogar com quem comprou nas outras. Isso afeta a escolha da rede.
2. **Conquistas em outra loja de PC?** Então o jogo precisa das conquistas da Epic também.

Por isso, isole a loja atrás de uma camada sua no código (`jogo-arquitetura`): conquista, nuvem e identidade em um lugar só.

## Cronograma mínimo

| Quando | O quê | Prazo da Epic |
|---|---|---|
| 60 dias antes | Conta, organização, produto, contratos, taxa | Até 10 dias úteis |
| Ao anunciar | Página do produto publicada | Revisão antes de ir ao ar |
| 30 dias | Build enviado. **Com multijogador, 4 semanas é o mínimo pedido** | 3 a 5 dias úteis por resposta |
| 14 dias | Revisão final | 3 a 5 dias úteis |
| Dia | Lançar | |

## Passos

1. **Cadastro** em dev.epicgames.com/portal: conta, organização, produto. Depois contratos, taxa de US$ 100 e dados de pagamento.
2. **Configuração do produto**, regiões e **classificação indicativa** pelo questionário IARC, feito no portal.
3. **Oferta base:** preço e datas. Preço novo só entra em promoção depois de 30 dias no ar.
4. **Página:** imagens, vídeo, descrição, requisitos, perguntas frequentes. Publique cedo para receber listas de desejos.
5. **Crie o artifact** e baixe o BuildPatch Tool em *Artifacts and Binaries*.
6. **Envie o build** (Windows):

   ```bat
   BuildPatchTool.exe -mode=UploadBinary ^
     -OrganizationId="ORG" -ProductId="PRODUTO" -ArtifactId="ARTIFACT" ^
     -ClientId="CLIENTE" -ClientSecretEnvVar="EPIC_BPT_SECRET" ^
     -BuildRoot="C:\builds\jogo" -CloudDir="C:\builds\epic-cache" ^
     -BuildVersion="1.0.0-win" -AppLaunch="Jogo.exe" -AppArgs=""
   ```

   `BuildRoot` e `CloudDir` precisam ser pastas diferentes. A versão não se repete, nem entre sistemas. Confira os nomes com `-mode=UploadBinary -help`, porque mudam entre versões da ferramenta.
7. **Teste na sandbox Dev** com uma chave de acesso gerada no portal, instalando pelo launcher.
8. **Passe para Stage** e clique em *Submit for Review* (*Release Management*).
   - *Queued for Review*: ainda dá para retirar.
   - *In Review*: não mexa, nada pode ser enviado para Stage.
   - Problemas achados: conserte em **Dev**, passe para Stage e envie de novo.
9. **Lance** com `jogo-lancamento` e baixe da loja como jogador.

## Conferir

- [ ] Instala, abre e fecha pelo launcher em máquina limpa
- [ ] Página descreve o que o build faz
- [ ] Classificação preenchida
- [ ] Conquistas iguais às das outras lojas, se houver
- [ ] Partida testada entre lojas diferentes, se houver multijogador
- [ ] Nenhum texto do jogo cita outra loja

## Armadilhas

- **Deixar a Epic para depois da Steam** sem ter previsto conquistas e crossplay.
- **Exclusividade por impulso.** O Epic First Run dá seis meses com 100% da receita em troca de não vender em outra loja de PC. Compare com quem já espera o jogo na Steam.
- **Segredo no repositório.** Se vazou, gere outro na hora.

## Skills para usar junto

`jogo-lancamento`, `jogo-arquitetura`, `unity-build-pipeline`, `unreal-packaging`.
