# Pesquisa: ProBuilder 6 e blockout

Verificado em 28/12/2026 na documentação do pacote 6.1.4.

## Como funciona
O ProBuilder edita malhas dentro da Scene view. A versão 6 trocou a janela por **contextos de ferramenta**:

| Quero | Onde fica na versão 6 |
|---|---|
| Criar forma | Overlay Tools > New Shape, ou Tools > ProBuilder > Editors > New Shape |
| Desenhar contorno | Overlay Tools > New PolyShape |
| Editar vértice, aresta ou face | Overlay Tools: contexto ProBuilder; modo no overlay Tool Settings |
| Ações da seleção | Botão direito na Scene view |
| Ações do objeto inteiro | Botão direito, categoria ProBuilder |
| Refazer medidas de uma forma | Overlay Tools > Edit ProBuilder Shape |
| Material | Tools > ProBuilder > Editors > Open Material Editor; Ctrl+Shift+clique aplica o Quick Material |
| Cor de vértice | Tools > ProBuilder > Editors > Open Vertex Color Editor |
| Suavização | Tools > ProBuilder > Editors > Open Smoothing Editor |
| UV de lightmap | Tools > ProBuilder > Editors > Open Lightmap UV Editor |
| Converter malha comum | Tools > ProBuilder > Object > Pro Builderize |
| Menu de overlays | Tecla ` na Scene view |
| Atalhos | Edit > Shortcuts, buscar ProBuilder |

Segurar **Ctrl** ao desenhar também prende na grade.

Uma Poly Shape continua editável depois de extrudada: dá para mover e criar pontos do contorno.

## Como é aplicado
Conforme a página do e-book da Unity:
- Formas simples para testar layout, sem arte nem luz.
- Nome com medida nas peças.
- Material ou cor separa interativo de estático, jogável de não jogável, quebrável de não quebrável.
- Arte 3D só depois do design aprovado. O artista pode pintar por cima de capturas do blockout.
- Pacotes prontos de protótipo e **kitbashing** (combinar peças de origens diferentes) aceleram a visualização.

## O que se espera
- Em um dia existe algo jogável do início ao fim.
- Mudar a fase leva minutos.
- A equipe discute a fase andando nela.

## Fontes
- Manual: https://docs.unity3d.com/Packages/com.unity.probuilder@6.0/manual/index.html
- E-book: https://unity.com/pt/blog/games/e-book-for-level-designers
- FBX Exporter: https://docs.unity3d.com/Packages/com.unity.formats.fbx@5.1/manual/index.html
- O código de cores da tabela é proposta deste conjunto.
