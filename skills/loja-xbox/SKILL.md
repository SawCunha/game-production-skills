---
name: loja-xbox
description: Conduz a publicação de um jogo no Xbox, no console e no Xbox para PC, com ID@Xbox, Partner Center, GDK, console comum como devkit, pacote MSIXVC, Xbox Requirements e certificação. Use quando falarem em publicar no Xbox, ID@Xbox, Partner Center, GDK, GDKX, MicrosoftGame.config, devkit, certificação, XR, Game Pass ou Microsoft Store. Não use para Steam (loja-steam), Epic (loja-epic) nem DirectX (grafico-directx12).
---

# Publicar no Xbox

**Objetivo único:** levar o jogo do cadastro no ID@Xbox à certificação e ao lançamento, no PC, no console ou nos dois.

## Antes, pesquise

Regras de 28/12/2026 em `references/regras.md`. O processo mudou em **2 de dezembro de 2026**: a aprovação prévia do conceito acabou e um console comum pode virar devkit. Vários guias, e até páginas da própria Microsoft, ainda descrevem o processo antigo. Vale o que o Partner Center mostrar.

Parte da documentação de console fica sob contrato de sigilo. O Claude trabalha com o que é público. Não cole material sob sigilo em lugar que o contrato não permita.

## Primeira decisão: PC ou console?

| | Xbox para PC | Console |
|---|---|---|
| Kit | GDK, público | GDKX, para membros do ID@Xbox |
| Testar em | O seu PC com Windows | Console comum ativado ou devkit |
| Esforço | Pacote, conta e serviços | Também memória, suspender e retomar, desempenho fixo |
| Unity | Pacotes GDK públicos | Módulo do Xbox, com licença **Pro ou Enterprise** |
| Unreal | Plugins GDK públicos desde a **5.8** | Extensões de plataforma, pedidas à Epic |

Para equipe pequena, o PC é o primeiro passo natural: aprende o Partner Center e os serviços sem o custo do console.

Precisa de **Windows** para empacotar. No Linux, reserve uma máquina ou servidor de build com Windows.

## Cronograma mínimo

| Quando | O quê | Prazo |
|---|---|---|
| 4 meses antes | Cadastro como parceiro e sigilo | Minutos a 3 dias úteis |
| | Verificação no Partner Center | 3 a 5 dias úteis |
| | ID@Xbox, contratos, dados fiscais | Conte semanas |
| 3 meses | Primeiro pacote rodando no alvo | |
| 6 semanas | Playtest privado, até 10 mil pessoas, sem certificação | |
| 4 semanas | Envio para certificação | 4 dias úteis por rodada no jogo digital |
| Reserva | **Conte com uma reprovação** | Nova rodada |

## Passos

1. **Cadastro** (do usuário): conta Microsoft **nova**, com verificação em duas etapas, nome legal, endereço. Sem taxa.
2. **Partner Center:** aceite o contrato e guarde o *Seller ID*. Depois, *Apply to ID@Xbox*.
3. **Crie o jogo** no Partner Center e marque os aparelhos: PC, console ou os dois.
4. **Anote a identidade** (*Game Setup > Identity*) para o `MicrosoftGame.config`.
5. **Integre pela engine:**
   - **Unity:** pacotes *Microsoft GDK API* e *Tools*. Console exige o módulo do Xbox liberado.
   - **Unreal 5.8:** ligue os plugins *Microsoft GDK* e preencha *Project Settings > MS Gaming (PC GDK)*. O editor gera o pacote. A 5.8 foi anunciada com suporte até o GDK de abril de 2026.
6. **Serviços:** entrada com a conta, conquistas, salvamento na nuvem, presença. Confira nos Xbox Requirements o que é obrigatório para o seu tipo de jogo.
7. **Empacote.** Fora do fluxo da engine, no PC: `references/regras.md` tem os comandos.
8. **Playtest** antes de certificar.
9. **Preencha tudo:** pacotes, propriedades, classificação indicativa, páginas, preço, dados do jogo, questionário de certificação.
10. **Certifique** pacotes, páginas e preço. Os três são obrigatórios.
11. **Publique** na sandbox RETAIL com `jogo-lancamento`.

## Conferir antes de enviar

- [ ] Submission Validator sem erro
- [ ] Suspender, retomar e trocar de jogo sem perder progresso
- [ ] Controle desligado no meio da partida: pausa e volta
- [ ] Trocar de conta e sair da conta
- [ ] Sem internet, e internet caindo no meio
- [ ] Salvamento cheio, corrompido e vindo de outro aparelho
- [ ] Botões mostrados na tela são os do Xbox
- [ ] Texto legível de longe, na TV
- [ ] Nenhuma referência a outra loja ou console
- [ ] Meta de quadros no console mais fraco que você promete

## Armadilhas

- **Tratar certificação como formalidade.** Suspender e retomar, controle e entrada de conta são as falhas mais comuns no primeiro porte. Projete para elas.
- **Ativar o console principal como devkit** sem ler as consequências. A volta ao uso normal não estava documentada em público.
- **Contar com o Game Pass.** É negociação à parte, não etapa da publicação.

## Skills para usar junto

`jogo-lancamento`, `jogo-ferramentas`, `grafico-directx12`, `unity-build-pipeline`, `unreal-packaging`.
