---
name: codigo-qualidade-csharp
description: Mantém a qualidade do código C# de um jogo Unity, com convenções, revisão, limites da linguagem por versão, analisadores Roslyn, asmdef e armadilhas do motor. Use quando falarem em revisar C#, code review, convenção, .editorconfig, analisador, Roslyn, asmdef, refatorar, "código bagunçado", record ou recurso novo do C# na Unity. Não use para escrever testes (codigo-testes-unity), lentidão (codigo-desempenho) nem C++ (codigo-qualidade-cpp).
---

# Qualidade do código C# na Unity

**Objetivo único:** código C# que compila na versão certa, segue uma regra só e não cai nas armadilhas da Unity.

## Antes de escrever, pesquise

1. **Como funciona:** a versão do C# da **sua** Unity (`ProjectSettings/ProjectVersion.txt`). Conselho de .NET comum costuma não servir.
2. **Como é aplicado:** o que o projeto já faz. Convenção existente vence preferência.
3. **O que se espera:** quais regras a máquina confere sozinha, para a revisão cuidar do resto.

## Limites da linguagem

| Unity | C# | Cuidado |
|---|---|---|
| Até a 6.7 | 9 | `init` não é suportado. `record` exige declarar `IsExternalInit` e não vai em tipo serializado |
| 7000.0 com API ".NET" | 14 | Isole com `#if NET10_0_OR_GREATER` se o código também roda em versão antiga |
| 7000.0 com .NET Standard 2.1 | 9 | Igual à linha de cima da 6.7 |

## Regras que evitam defeito

| Evite | Use | Por quê |
|---|---|---|
| `obj?.Metodo()` e `??` com objeto da Unity | `if (obj != null)` | Objeto destruído não é nulo para o C#, só para a Unity |
| Campo público para o Inspector | `[SerializeField] private` | Ninguém de fora altera |
| Renomear campo serializado direto | `[FormerlySerializedAs("antigo")]` | Senão os valores das cenas somem |
| `GetComponent` e busca por nome a cada quadro | Guardar em `Awake` | Custo repetido |
| `async void` | `Awaitable` ou `async Task`, com cancelamento | Erro some, e a tarefa segue depois do objeto morto |
| Evento sem cancelar | `OnEnable` inscreve, `OnDisable` cancela | Vazamento e chamada em objeto destruído |
| Estático sem reinício | Reiniciar no `RuntimeInitializeOnLoadMethod` | Sem recarga de domínio, o valor sobrevive entre execuções |
| Regra do jogo dentro do `MonoBehaviour` | Classe C# comum, chamada por ele | Dá para testar sem abrir cena |

## Montar a conferência automática

1. **`.editorconfig`** na raiz, com nomes, espaços e gravidade das regras. Um arquivo, valendo para editor de código e revisão.
2. **Assembly Definitions**: `Jogo.Nucleo` (sem `UnityEngine` quando possível), `Jogo`, `Jogo.Editor`, `Jogo.Testes`. Limitam quem enxerga quem e aceleram a compilação.
3. **Analisadores Roslyn**: ponha a DLL em `Assets`, desmarque *Any Platform*, *Editor* e *Standalone*, e aplique o rótulo exato `RoslynAnalyzer`. Ele vale para o asmdef da pasta. Na raiz de `Assets`, vale para tudo.
   - `Microsoft.Unity.Analyzers` conhece as armadilhas da Unity.
4. Comece com as regras em **aviso**. Vire erro só o que já está zerado, senão ninguém compila.

## Revisar

Leia a mudança inteira, nesta ordem, e pare no primeiro grupo com problema sério:

1. **Faz o que a ficha pede?** Nem mais, nem menos.
2. **Quebra algo?** Cena, prefab, salvamento antigo, objeto destruído, ordem de `Awake`.
3. **Dá para testar?** Se a regra só roda com a cena aberta, separe.
4. **Custo no laço?** Alocação em `Update`, LINQ, texto montado a cada quadro.
5. **Dá para entender?** Nome diz o que é, função faz uma coisa.

Escreva cada achado com **gravidade, lugar, consequência e correção**. "Poderia ser mais limpo" não é achado.

## Refatorar

1. Teste cobrindo o comportamento atual, antes de mexer.
2. Um tipo de mudança por commit: renomear, mover, extrair.
3. Renomear classe de `MonoBehaviour`: arquivo com o mesmo nome e `.meta` preservado. Renomeie pelo editor ou pela IDE.
4. Abra as cenas e os prefabs afetados. Compilar não prova nada aqui.

## Conferir

- Compila sem aviso novo.
- Nenhum script ausente nas cenas afetadas.
- Testes passam (`codigo-testes-unity`).

## Skills para usar junto

`unity-coder`, `unity-architect`, `unity-csharp-scripting`, `unity-lifecycle`, `csharp-refactoring`.

Fontes em `references/pesquisa.md`.
