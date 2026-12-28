# Pesquisa: dados na Unreal

Verificado em 28/12/2026 na documentação da UE 5.9.

## Como funciona
- **Data Table**: linhas com a mesma estrutura. A coluna Name é a chave. Aceita números, textos e referências a assets.
- **Curve Table**: só números. Depois de Name, cada coluna é um valor de X e cada célula é o Y. Pode ser curva simples ou rica, editável no próprio editor.
- **Row Handle**: guarda tabela e nome da linha, para o designer escolher no Details.

Exemplo de Data Table:

    Name,Custo,Dps,AlcanceCm
    Torre_Basica,100,20,800
    Torre_Gelo,150,8,700

Exemplo de Curve Table (vida do inimigo por onda):

    Name,1,5,10,20
    Drone,50,90,160,400
    Blindado,200,340,600,1500

Referência a asset dentro do CSV precisa de aspas duplas em volta do tipo.

Na importação, a chave padrão é Name em JSON e o primeiro campo em CSV.

Em C++, o resultado de uma busca não deve ser guardado além da função, para a reimportação valer.

## Como é aplicado
1. O designer ajusta a planilha e roda `curva_custo.py`.
2. Exporta o CSV para `Content/Dados/fonte/` ou pasta equivalente.
3. Reimport e teste.

## O que se espera
- Uma rodada de balanceamento leva minutos.
- O histórico do CSV mostra quem mudou o quê e quando.

## Fontes
- https://dev.epicgames.com/documentation/unreal-engine/data-driven-gameplay-elements-in-unreal-engine
