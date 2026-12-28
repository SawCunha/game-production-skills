---
name: unreal-editor-dados
description: Guarda os números do jogo no Unreal Editor 5 em Data Tables, Curve Tables e Data Assets, com importação de CSV e uso em Blueprint, para balancear sem recompilar. Use quando falarem em Data Table, Curve Table, Data Asset, importar CSV ou planilha na Unreal, linha de tabela, balancear pelo editor ou números espalhados em Blueprints. Não use para decidir os números (gd-balanceamento, gd-economia) nem para carregar assets por C++ (parceira ue-data-assets-tables).
---

# Dados do jogo na Unreal

**Objetivo único:** tirar os números de dentro da lógica e pôr em tabelas que o designer muda sozinho.

## Antes de mexer, pesquise

1. **Versão** no `.uproject` e o que o projeto já usa. Não crie uma segunda fonte para o mesmo número.
2. **Como funciona e como é aplicado:** `references/pesquisa.md`.
3. **O que se espera:** leia os CSV de `gd-balanceamento`. Quem vai editar, no editor ou em planilha?

## Escolha o formato

| Preciso de | Use |
|---|---|
| Muitas linhas com as mesmas colunas (torres, itens) | **Data Table** |
| Um número que muda com nível ou tempo (vida por onda) | **Curve Table** |
| Um item com muitas referências e variações | **Data Asset** |
| Um número só de um Blueprint | Variável editável na instância |

## Passos

1. **Defina a fonte da verdade:** o CSV ou o editor. Nunca os dois. Com CSV, ninguém edita a tabela na Unreal, porque a próxima importação apaga.
2. **Crie a estrutura da linha.** Em Blueprint, *Blueprint > Structure*. Em C++, peça à parceira uma struct que herda de `FTableRowBase`. Unidade no nome: `AlcanceCm`, `RecargaS`.
3. **Prepare o CSV:** primeira coluna **Name**, que é a chave. As outras com o nome igual ao da struct. Chave curta, sem espaço e que nunca muda (`Torre_Gelo`).
4. **Importe:** Content Browser, *Import*, escolha DataTable e o tipo da linha. Deixe **Ignore Extra Fields** e **Ignore Missing Fields** desligados, para o erro aparecer.
5. **Use no Blueprint:** variável do tipo **Data Table Row Handle**, com a tabela e a linha escolhidas no Details, e o nó **Get Data Table Row**. Trate sempre a saída de linha não encontrada.
6. **Curvas:** importe como CurveTable e escolha a interpolação: Constant para degraus, Linear ou Cubic para subida contínua.
7. **Atualize:** botão direito no asset, **Reimport**. Ele lê o mesmo caminho de arquivo, então mantenha o CSV em lugar fixo no projeto.
8. **Leia na hora do uso.** Copiar o valor no começo do jogo faz a mudança não aparecer.

## Conferir

- Mudou um número no CSV, reimportou, e o jogo mudou sem recompilar.
- Nome de linha errado gera aviso claro, não valor zero em silêncio.
- Uma busca pelo número antigo em Blueprints não acha cópia perdida.
- Todas as linhas foram usadas em um teste rápido, por exemplo criando uma de cada.
- O CSV está no controle de versão.

## Armadilhas

- **Separador decimal.** Planilha em português exporta `1,5` e usa `;`. A Unreal espera `1.5` e vírgula entre colunas. Confira o arquivo em um editor de texto.
- **Renomear coluna da struct** pode zerar valores. Exporte antes.
- **Referência direta a malhas pesadas** na tabela carrega tudo junto. Peça referência suave (soft) ao programador.
- **Trocar a chave de uma linha** quebra quem apontava para ela.

## Skills de código para usar junto

`ue-data-assets-tables`, `unreal-blueprints`, `ue-gameplay-abilities`.
