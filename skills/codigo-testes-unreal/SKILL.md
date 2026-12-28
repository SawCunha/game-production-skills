---
name: codigo-testes-unreal
description: Escolhe o tipo certo de teste automático na Unreal e o escreve em C++, entre Low-Level Tests, Automation, Spec, CQTest, Functional Test e Gauntlet, com execução por linha de comando e CI. Use quando falarem em testar C++ da Unreal, automation test, CQTest, functional test, Gauntlet, Catch2, GoogleTest ou relatório de testes. Não use para teste com jogadores (gd-playtest), medir desempenho (codigo-desempenho) nem Unity (codigo-testes-unity).
---

# Testes automáticos na Unreal

**Objetivo único:** o teste mais barato que prova o comportamento.

## Antes de escrever, pesquise

1. **Como funciona:** as macros da **sua** versão. Mudaram na 5.x, e muito exemplo na internet é antigo.
2. **Como é aplicado:** testes no projeto e nos plugins da engine.
3. **O que se espera:** o que dói se quebrar?

## Escolha

Comece em cima e desça só se precisar:

| Preciso de | Use | Custo |
|---|---|---|
| Conta e regra em módulo sem `UObject` | **Low-Level Tests** (Catch2) | Segundos, sem editor. Montagem trabalhosa |
| Conta e regra comuns | **Automation**, `IMPLEMENT_SIMPLE_AUTOMATION_TEST` | Segundos, com editor |
| Vários casos com preparação igual | **CQTest** ou **Spec** | Idem |
| Ator, colisão, mundo | **CQTest** com mundo de teste | Médio |
| Um trecho de fase | **Functional Test**, em mapa próprio | Alto |
| O jogo empacotado inteiro | **Gauntlet** | Muito alto |

Equipe pequena: Automation ou CQTest para regras, **um** Functional Test que abre a fase principal, e pronto. Gauntlet e Low-Level Tests só com dor que justifique.

GoogleTest serve para biblioteca C++ separada da engine.

## Passos

1. Tire a regra do ator: função ou `struct` que recebe dados e devolve resultado.
2. Módulo de testes próprio, do tipo que não vai para o build final.
3. Veja o teste falhar antes do conserto.

```cpp
#include "Misc/AutomationTest.h"

IMPLEMENT_SIMPLE_AUTOMATION_TEST(FVendaDevolveMetade, "MeuJogo.Economia.VendaDevolveMetade",
    EAutomationTestFlags_ApplicationContextMask | EAutomationTestFlags::ProductFilter)

bool FVendaDevolveMetade::RunTest(const FString& Parameters)
{
    TestEqual(TEXT("vender por 100 devolve 50"), FEconomia::ValorDeVenda(100), 50);
    return true;
}
```

   Em versões antigas, a máscara se escreve `EAutomationTestFlags::ApplicationContextMask`. Siga o que os testes da sua engine usam.
4. Nome com pontos, `MeuJogo.Sistema.Caso`: é por ele que se roda um grupo.
5. Espera em teste assíncrono é por condição com limite, não por segundos.

## Rodar

```bash
UnrealEditor-Cmd "$PWD/MeuJogo.uproject" -unattended -nullrhi -nosplash \
  -ExecCmds="Automation RunTest MeuJogo;Quit" -ReportExportPath="$PWD/Saved/Testes"
```

- Sai JSON e HTML. `-ResumeRunTest`, com o mesmo caminho, continua do primeiro que não rodou.
- `-nullrhi` não desenha: tire em teste que compara imagem.
- Confira o **relatório**, não só se o programa fechou.

Gauntlet, com o editor:

```bash
RunUAT RunUnreal -project=MeuJogo.uproject -build=editor -test=UE.EditorAutomation -runtest=MeuJogo
```

Para jogo empacotado, o teste é `UE.TargetAutomation`.

## Conferir

- Falha sem a mudança, passa com ela.
- O relatório lista o teste pelo nome. Filtro errado roda zero testes e parece sucesso.
- O módulo de testes não entra no Shipping.

## Skills para usar junto

`ue-testing-debugging` (a mais atual, para a 5.8), `unreal-automation-system` (Automation Driver e CI), `cpp-testing` (C++ fora da engine).

Fontes em `references/pesquisa.md`.
