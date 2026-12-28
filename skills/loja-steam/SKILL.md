---
name: loja-steam
description: Conduz a publicação de um jogo na Steam do cadastro ao botão de lançar, com taxa, verificação, página, imagens, Coming Soon, revisões, preço, demo e cronograma com os prazos mínimos. Use quando falarem em publicar na Steam, Steamworks, Steam Direct, página da Steam, Coming Soon, wishlist, playtest da Steam ou "quanto tempo antes". Não use para montar depots e enviar o build pelo steamcmd (parceira steam-publish), Epic (loja-epic) nem Xbox (loja-xbox).
---

# Publicar na Steam

**Objetivo único:** levar o jogo até o lançamento na Steam sem descobrir tarde um prazo obrigatório.

## Antes, pesquise

Regras de 28/12/2026 em `references/regras.md`. Confira a página oficial de cada item antes de prometer data: a Valve muda sem aviso longo.

## O que é seu e o que é do Claude

Conta, contrato, banco, imposto, pagamento e o clique final são **do usuário**. O Claude prepara textos, listas, imagens nas medidas, configuração e conferência. Nunca peça senha, dado bancário ou documento na conversa.

## Cronograma mínimo

Conte de trás para a frente a partir da data desejada:

| Quando | O quê | Por quê |
|---|---|---|
| 6 meses ou mais antes | Página em Coming Soon | Juntar listas de desejos. Quanto antes, melhor |
| 60 dias | Conta, contrato, taxa paga, verificação | 30 dias obrigatórios entre pagar e lançar, nos primeiros jogos |
| 30 dias | Página enviada para revisão | 3 a 5 dias úteis, reserve 7 |
| **14 dias** | Página **pública** | Mínimo obrigatório. A data também trava aqui |
| 10 dias | Build enviado para revisão | 3 a 5 dias úteis, reserve 7 |
| Dia | Apertar o botão | Nada é lançado sozinho |

## Passos

1. **Cadastro** no Steamworks: contrato, taxa de US$ 100 por jogo, dados de banco e imposto, identidade. O nome legal tem de ser igual ao do banco. Fora dos Estados Unidos há formulário próprio e pode haver retenção: vale um contador.
2. **Página.** Nome, descrição curta, descrição longa, etiquetas, requisitos, idiomas, imagens e vídeo. As cinco primeiras coisas vistas são cápsula, vídeo, primeiras imagens, descrição curta e etiquetas: gaste o tempo nelas.
3. **Questionário de conteúdo**, incluindo o uso de IA generativa no jogo e na página. Responda a verdade: omitir pode derrubar a página.
4. **Preço** com os valores regionais sugeridos, revisando o do Brasil. O preço passa pela mesma revisão da página.
5. **Marque como pronta para revisão.** Aprovada, ela **não** fica pública sozinha: clique em *Post as Coming Soon*.
6. **Build.** Depots, pacotes e envio com a parceira `steam-publish`. Suba primeiro numa branch de teste, instale pela Steam e jogue.
7. **Revisão do build.** Ele precisa ter o que a página promete. Pode continuar atualizando durante e depois.
8. **Extras, só o que o jogo usa:** conquistas, Cloud, controle, cartas, demo, Steam Playtest. Conquista e salvamento na nuvem costumam valer o esforço.
9. **Lance** com `jogo-lancamento`. A conta precisa das permissões *Publish app changes to Steam* e *Manage pricing and discounts*.

## Conferir

- [ ] Página pública há 14 dias ou mais
- [ ] 30 dias desde o pagamento da taxa
- [ ] Build aprovado e instalado pela Steam em máquina limpa
- [ ] Jogo abre com a Steam fechada, ou avisa com clareza
- [ ] Cada recurso marcado na página existe no jogo
- [ ] Linux ou Steam Deck só marcado se foi testado
- [ ] Lançamento em dia útil, com alguém disponível nas 48 horas seguintes

## Armadilhas

- **Pagar a taxa na véspera.** Os 30 dias não têm atalho.
- **Data de mentira** para preencher o campo: a 14 dias dela, só a Valve muda.
- **Imagem de loja com texto, prêmio ou nota.** As imagens de tela devem mostrar o jogo.

## Skills para usar junto

`steam-publish`, `jogo-lancamento`, `unity-build-pipeline`, `unreal-packaging`.
