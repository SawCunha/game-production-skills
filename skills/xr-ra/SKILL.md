---
name: xr-ra
description: Projeta e configura jogo de realidade aumentada em celular e de realidade mista em headset, com AR Foundation, ARCore, ARKit, passthrough, sala escaneada, âncoras, oclusão, permissões e privacidade, na Unity ou na Unreal. Use quando falarem em RA, AR, realidade aumentada, realidade mista, MR, passthrough, AR Foundation, ARCore, ARKit, MRUK, âncora ou Vision Pro. Não use para realidade virtual fechada (xr-vr).
---

# Realidade aumentada e mista

**Objetivo único:** um jogo que usa o lugar real de quem joga, funciona em lugares ruins e respeita a câmera dos outros.

## Antes de escrever, pesquise

1. **Como funciona:** `references/estado.md` (28/12/2026) e a tabela de recursos por aparelho do AR Foundation.
2. **Como é aplicado:** 3 jogos do tipo, jogados em casa **e** na rua.
3. **O que se espera:** celular ou headset? São jogos diferentes.

| | Celular (RA) | Headset (mista) |
|---|---|---|
| Mãos | Ocupadas, segurando o aparelho | Livres |
| Sessão | 1 a 5 minutos, o braço cansa | 15 a 30 minutos |
| Público | Enorme | Pequeno |
| Bom para | Mesa, chão, objeto, rua | A sala inteira |

**O teste da ideia:** se o jogo fica igual com a câmera desligada, a RA é enfeite. Tire-a e ganhe bateria, público e simplicidade.

## Escolha

- **Unity com AR Foundation**: um projeto para Android, iPhone, Quest e Android XR. É o caminho mais curto.
- **Unreal**: celular pelo *Handheld AR Template*, com ARKit e ARCore. Atenção: na Unreal, o OpenXR é só para headset. Celular e headset são caminhos separados.
- **Vision Pro**: PolySpatial, com plano pago da Unity.

## Configurar na Unity

1. AR Foundation, ARCore e ARKit na **mesma versão**.
2. *XR Plug-in Management*: ligue o provedor de cada plataforma.
3. *ARCore > Requirement*:
   - **Required**: a loja só mostra a quem tem aparelho compatível.
   - **Optional**: instala em todos. O jogo precisa funcionar sem RA.
4. Na abertura, confira o suporte e instale o serviço que faltar. Vale para os dois modos.
5. Quest: *Unity OpenXR: Meta* e, para sala e móveis, o MRUK.

## Projetar para o mundo real

O lugar de quem joga é escuro, pequeno, bagunçado e tem gente passando.

1. **Achar a superfície é o seu tutorial.** Mostre o que fazer ("mova o celular devagar") e o que já foi achado. Sem superfície em 10 segundos, ofereça ajuda e outro jeito.
2. **Escala ajustável.** O tabuleiro cabe em 40 cm. Dê botão de reposicionar.
3. **Parece no lugar:** sombra no chão, luz estimada do ambiente, oclusão quando houver.
4. **Âncora** em tudo que fica parado. Objeto que escorrega quebra a ilusão.
5. **Perdeu o rastreamento?** Pause, diga por quê e volte de onde parou.
6. **Não peça para andar para trás** nem olhar só a tela enquanto anda. Avise para olhar em volta, e nunca ponha objetivo em rua, escada ou propriedade alheia.
7. **Modo sem RA** quando der, para quem está no ônibus.

Em headset:
- Leia a sala, mas tenha plano para sala **não** escaneada.
- Deixe o centro da visão livre: objeto opaco grande esconde móvel de verdade.
- Porta, janela e pessoa ficam visíveis sempre.

## Câmera e privacidade

É requisito de loja e é respeito.

1. Peça a permissão **na hora de usar**, dizendo para quê. Negou? O jogo explica e segue sem RA.
2. iPhone: texto de uso da câmera preenchido, em linguagem comum.
3. ARCore: avise, com destaque, que o jogo usa o serviço do Google e como ele trata os dados. Âncora em nuvem e localização pedem aviso próprio.
4. Quest: acesso à imagem da câmera tem permissão à parte. Passthrough comum não precisa dela: **não peça se só quer mostrar a sala**.
5. Não grave nem envie imagem sem pedido claro. A câmera pega gente que não aceitou nada.
6. Jogo para crianças tem regra extra em toda loja: confira antes de projetar.

## Desempenho

Câmera, rastreamento e jogo ao mesmo tempo esquentam o celular. Meta de 30 quadros estáveis, medida **depois de 10 minutos**. Desligue a detecção de superfície quando o jogador já posicionou.

## Testar

- **XR Simulation** do AR Foundation: salas virtuais no editor, sem gerar build. Não substitui o aparelho.
- MRUK carrega sala de prefab ou arquivo, para testar várias sem sair da cadeira.
- **Lugares de teste obrigatórios:** quarto à noite, mesa branca lisa, chão de cerâmica com reflexo, sala cheia, sol forte.

## Conferir

- [ ] Do ícone ao primeiro objeto no lugar em menos de 30 segundos
- [ ] Funciona nos cinco lugares, ou explica por que não
- [ ] Permissão negada não trava o jogo
- [ ] Ligação, bloqueio de tela e volta não perdem a partida
- [ ] Um Android mediano, não só o seu
- [ ] Política de privacidade fala da câmera

## Armadilhas

- **Demonstração que só roda no escritório.**
- **Mecânica que exige sala grande.** Pouca gente tem.
- **Supor que todo aparelho faz tudo.** Oclusão, malha e corpo variam: consulte na abertura.

## Skills para usar junto

`hz-unity-meta-mixed-reality-utility-kit`, `hz-unity-passthrough-camera-access`, `hz-immersive-designer`, `create-xr` (base do projeto; não cobre realidade mista).
