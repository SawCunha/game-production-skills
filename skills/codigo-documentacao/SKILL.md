---
name: codigo-documentacao
description: Documenta o código de um jogo em C# ou C++ só onde ajuda, com comentário XML ou de cabeçalho da Epic, README, registro de decisão (ADR) e site com DocFX ou Doxygen. Use quando falarem em documentar código, comentário XML, summary, docstring, Doxygen, DocFX, README do projeto, ADR ou "ninguém entende esse sistema". Não use para documento de design (skills gd-), notas de versão (jogo-lancamento) nem mapear projeto herdado (jogo-adotar).
---

# Documentação do código

**Objetivo único:** quem abrir o projeto daqui a seis meses, inclusive você, entende o que não está no código.

## Antes de escrever, pesquise

1. **Como funciona:** o formato da linguagem, abaixo.
2. **Como é aplicado:** o que o projeto já usa.
3. **O que se espera:** quem vai ler? Só você, uma equipe, ou quem compra o seu pacote?

## O que documentar

| Escreva | Não escreva |
|---|---|
| **Por que** é assim, e o que já se tentou | O que a linha faz |
| Unidade e faixa: segundos, graus, 0 a 1 | "Obtém a vida" em `GetVida` |
| O que é proibido: "chame só no servidor" | Histórico do arquivo: isso é o git |
| Efeito que surpreende | Comentário que promete arrumar depois, sem ficha |

Se precisa de um parágrafo para explicar **o que** faz, melhore o nome ou divida a função primeiro.

## Onde fica cada coisa

| Assunto | Lugar |
|---|---|
| Como rodar, versão da engine, como gerar build | `README.md` na raiz, em uma tela |
| Sistemas e regras do código | `docs/tecnico/arquitetura.md` |
| Decisão difícil de desfazer | `docs/tecnico/decisoes/0001-titulo.md` |
| Contrato de uma classe | No código |
| O que mudou | `CHANGELOG.md`, pela `jogo-tarefa` |

Uma informação, um lugar. Os outros apontam para ele.

## C# na Unity

```csharp
/// <summary>Decide quem a torre ataca. Separada da torre para testar sem cena.</summary>
public interface ISeletorDeAlvo
{
    /// <summary>Escolhe o alvo ou devolve null se não há inimigo ao alcance.</summary>
    /// <param name="alcance">Em metros, maior que zero.</param>
    Inimigo Escolher(IReadOnlyList<Inimigo> inimigos, float alcance);
}
```

- Campo do Inspector: `[Tooltip("Segundos entre tiros")]`. Quem ajusta não abre o código.
- Só o que é público entre asmdefs precisa de comentário XML.

## C++ na Unreal

O comentário do método fica **uma vez**, na declaração pública:

```cpp
/**
 * Decide quem a torre ataca. Separado do ator para testar sem mundo.
 */
class FSeletorDeAlvo
{
public:
    /**
     * Escolhe o alvo mais próximo, ou nullptr se não há inimigo ao alcance.
     * @param AlcanceCm  Em centímetros, maior que zero.
     */
    AInimigo* Escolher(TConstArrayView<AInimigo*> Inimigos, float AlcanceCm) const;
};
```

- O da classe diz que **problema** ela resolve.
- `@return` sai se a frase principal já disse.
- Comentário acima de `UPROPERTY` e `UFUNCTION` vira dica no editor e no Blueprint: escreva para quem faz a fase.

## Registro de decisão

Só para o que é caro de desfazer: rede, salvamento, ECS, loja. Meia página:

```markdown
# 0003 Salvamento em JSON com versão
Data: / Estado: aceita (ou substituída pela 0007)
## Situação
## Decisão
## O que foi descartado, e por quê
## Consequências, boas e ruins
```

Não edite decisão antiga. Escreva outra que a substitui.

## Site de referência

DocFX (C#) ou Doxygen (C++) **só** se outras pessoas usam o seu código como pacote. Para o jogo, ninguém lê, e vira mais uma coisa para manter.

## Conferir

- Alguém roda o projeto seguindo só o README.
- Todo comando citado foi executado hoje.
- Nenhum comentário contradiz o código ao lado. Achou um, conserte ou apague.

## Skills para usar junto

`csharp-docs`, `documentation-and-adrs`, `jogo-arquitetura`.

Fontes em `references/pesquisa.md`.
