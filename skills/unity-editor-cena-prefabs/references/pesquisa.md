# Pesquisa: cenas e prefabs

## Como funciona
Prefab é um GameObject salvo como asset. A instância guarda só as diferenças (overrides). Variante é um prefab cuja base é outro prefab. Prefab aninhado mantém a ligação com o próprio original.

Ordem em que um valor é decidido: instância, depois variante, depois base. O mais próximo da cena vence, e por isso um override esquecido faz a mudança na base "não funcionar".

## Como é aplicado
- O e-book da Unity recomenda nome descritivo com medida, como `P_GenericWall_200x300cm`, e textos flutuantes na cena para explicar a intenção.
- Kits modulares usam uma unidade comum (por exemplo, 2 m) e peças de canto, reta, ponta e transição.

| Situação | Use |
|---|---|
| Mesma peça, outra cor ou vida | Prefab Variant |
| Peça dentro de peça | Prefab aninhado |
| Mesmos números em muitos objetos | ScriptableObject |
| Conjunto para arrastar junto | Prefab com raiz vazia |
| Parte do mapa editada por outra pessoa | Cena aditiva |

## O que se espera
- Trocar a arte de uma parede é editar um prefab, não 200 objetos.
- Quem chega ao projeto acha qualquer peça em menos de um minuto.

## Fontes
- https://unity.com/pt/blog/games/e-book-for-level-designers
- Guias de boas práticas: https://docs.unity3d.com/6000.0/Documentation/Manual/best-practice-guides.html
- Pesquisado em 28/12/2026. O e-book foi lido pela página do blog. O funcionamento de Prefab e Variant vem de conhecimento geral da Unity 6: confirme no manual da versão do projeto.
