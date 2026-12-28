---
name: codigo-testes-unity
description: Decide o que testar e escreve testes automáticos em C# na Unity com Unity Test Framework, em EditMode e PlayMode, com cobertura e execução em CI. Use quando falarem em teste unitário, NUnit, EditMode, PlayMode, UnityTest, TDD, cobertura, teste que falha às vezes ou testar C# do jogo. Não use para teste com jogadores (gd-playtest), medir desempenho (codigo-desempenho) nem Unreal (codigo-testes-unreal).
---

# Testes automáticos na Unity

**Objetivo único:** testes que avisam quando o jogo quebra, e que ninguém tem vontade de desligar.

## Antes de escrever, pesquise

1. **Como funciona:** versão do `com.unity.test-framework` no `manifest.json`. A 1.x e a 2.x diferem.
2. **Como é aplicado:** testes que já existem no projeto.
3. **O que se espera:** o que dói se quebrar? Teste isso.

## O que vale testar

| Vale muito | Vale às vezes | Não vale |
|---|---|---|
| Regra e conta: dano, custo, economia | Fluxo de uma cena: abrir, vencer, voltar | Aparência e sensação |
| Salvar e carregar, com arquivo antigo e corrompido | Física com resultado claro | Código da Unity |
| Cada defeito consertado | Interface principal | Número de balanceamento que muda toda semana |

Jogo pequeno: 20 testes bons nas duas primeiras linhas da esquerda valem mais que 80% de cobertura.

## EditMode ou PlayMode

- **EditMode**: rápido, sem rodar o jogo. É onde fica a maioria. Exige regra em classe C# comum.
- **PlayMode**: roda o jogo. Só para o que depende de quadro, física ou cena.

Se tudo exige PlayMode, o problema é a separação do código, não o teste.

## Passos

1. Crie `Testes/EditMode` e `Testes/PlayMode`, cada uma com asmdef de teste referenciando o do jogo.
2. Escreva o teste **antes** do conserto e veja-o falhar. Teste que nunca falhou não provou nada.
3. Um comportamento por teste, com nome que conta a história: `Vender_TorreCongelada_DevolveMetade`.

```csharp
public class CarteiraTestes
{
    [TestCase(100, 50)]
    [TestCase(0, 0)]
    public void Vender_DevolveMetade(int custo, int esperado)
    {
        var carteira = new Carteira();
        carteira.Vender(custo);
        Assert.AreEqual(esperado, carteira.Saldo);
    }
}
```

4. Em PlayMode, espere a **condição** com limite de tempo, não um número fixo de segundos. Destrua o que criou no `TearDown`.
5. Código assíncrono: `[Test] public async Task`. Não use `[UnityTest]` com `Task`, nem `Assert.ThrowsAsync`, que pode travar o editor: capture a exceção e confira depois.
6. Aleatório: semente fixa, passada de fora.

## Rodar

Com a CLI, use a skill `unity-cli`. Direto pelo editor, fechado:

```bash
Unity -batchmode -projectPath . -runTests -testPlatform EditMode -testResults resultado.xml -logFile -
```

Não junte `-quit` com `-runTests`: o editor pode fechar antes de terminar.

**Cobertura** (pacote `com.unity.testtools.codecoverage`) são três execuções:

```bash
Unity -batchmode -projectPath . -runTests -testPlatform editmode -debugCodeOptimization -enableCodeCoverage -coverageResultsPath cob -coverageOptions "assemblyFilters:+Jogo.*;dontClear"
Unity -batchmode -projectPath . -runTests -testPlatform playmode -debugCodeOptimization -enableCodeCoverage -coverageResultsPath cob -coverageOptions "assemblyFilters:+Jogo.*;dontClear"
Unity -batchmode -projectPath . -debugCodeOptimization -enableCodeCoverage -coverageResultsPath cob -coverageOptions "generateHtmlReport;assemblyFilters:+Jogo.*" -quit
```

Use a cobertura para achar regra importante **sem** teste, não como meta.

## CI para uma pessoa

EditMode a cada envio; PlayMode e build uma vez por dia ou antes de versão. A licença da Unity em servidor tem regra própria: confira a sua.

## Conferir

- O teste novo falha sem a mudança e passa com ela.
- A suíte de EditMode roda em menos de um minuto.
- Rodou dez vezes com o mesmo resultado.

## Teste que falha às vezes

Conserte ou apague em um dia. Causas comuns: ordem entre testes, estático que não reiniciou, espera por tempo, semente solta. Repetir até passar esconde defeito de verdade.

## Skills para usar junto

`unity-tests-write`, `unity-testing`, `unity-test-framework`, `test-review`, `unity-cli`.

Fontes em `references/pesquisa.md`.
