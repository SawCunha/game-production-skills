# Regras do Xbox conferidas em 28/12/2026

## O que mudou em 02/12/2026
- Sem aprovação prévia do conceito, o que poupa até 14 dias úteis segundo o Xbox.
- Continuam: verificação de identidade, jurídica, de segurança e certificação.
- Membro do ID@Xbox pode ativar um console comum como devkit (XRAD), usando o GDKX. Ele tem menos recursos que um devkit dedicado.
- Playtest: até 10 mil pessoas, PC e console, sem certificação nem página completa.
- **Xbox CLI**, em preview: automatiza partes do Partner Center. https://github.com/xbox/cli

Uma declaração da chefia do Xbox falou em aprovação em um dia na maioria dos casos, e não em fim da etapa. Na prática, siga o que o portal pedir.

## Dinheiro
- Cadastro sem taxa.
- A loja fica com 12% das vendas de jogo de PC e 30% das de console, segundo guias recentes. Confirme no contrato.
- Unity no console exige licença Pro ou Enterprise.

## Certificação

| Envio | Dias úteis |
|---|---|
| Jogo digital, versão final | 4 |
| Atualização digital | 2 |
| Disco | 5 |
| Página da loja | Cerca de 1 |
| Preço | Cerca de 5 |

Valem os *Xbox Requirements* de console e PC. A lista marca o que se aplica a cada um e muda durante o ano.

## Empacotar para PC pela linha de comando

No prompt do GDK, no Windows:

```bat
makepkg genmap /f layout.xml /d C:\build\jogo
makepkg pack /f layout.xml /d C:\build\jogo /pc /pd C:\saida
wdapp install C:\saida\jogo.msixvc
```

- `MicrosoftGame.config` e os ícones ficam na raiz da pasta do jogo.
- Tire arquivos PDB e referências a outras lojas.
- O PC de teste precisa do modo de desenvolvedor.
- Para enviar, empacote com chave: `makepkg genkey` e depois `pack ... /lk chave.lekb`. Envie o pacote e o `.ekb`.
- A página original foi arquivada e aponta para docs.xbox.com. Confira se o seu GDK usa MSIXVC2.

## Fontes
- https://news.xbox.com/en-us/2026/12/02/making-easier-build-and-ship-games-xbox/
- https://docs.xbox.com/publishing/game-publishing/concepts/certification/certification-guide
- https://docs.xbox.com/publishing/certification/console-cert-tested-requirements
- https://docs.xbox.com/publishing/game-publishing/tutorial-xbox-managed/how-to-certify-a-game
- https://devdocs.xbox.com/home/onboarding (cópia de outubro, com o processo antigo)
- https://developer.microsoft.com/en-us/games/articles/2026/06/building-xbox-games-with-unreal-engines-new-gdk-plug-ins/
- https://support.unity.com/hc/en-us/articles/115005327866-How-do-I-develop-to-Xbox-platforms
- https://learn.microsoft.com/en-us/gaming/gdk/docs/features/common/packaging/overviews/packaging-getting-started-for-pc
- A lista "Conferir" e o cronograma com folga são orientação deste conjunto. O oficial é o Xbox Requirements.
