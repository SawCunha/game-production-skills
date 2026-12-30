# Mudar uma skill e publicar

Para quem edita este repositório.

[Voltar ao README](../README.md)

Edite em `skills/NOME/` ou `agents/`. Para experimentar antes de publicar, rode do clone com `SKILLS_JOGO_VERSAO=local`:

```bash
SKILLS_JOGO_VERSAO=local sh install.sh ~/projetos/meu-jogo
```

Sem isso, até do clone ele instala a última versão publicada. Escreva em inglês e rode `uv run test_skills.py`, que confere o padrão da Anthropic. Mexeu no instalador ou no `plan.py`? Rode também `uv run test_installer.py`.

## Publicar uma versão

1. Aumente o número em `VERSION`, como `1.3.0`.
2. Escreva o que mudou no `CHANGELOG.md`, em `## 1.3.0 (data)`.
3. Envie para a `main`, direto ou por pull request.

O GitHub Actions testa no Windows e no Linux, gera os pacotes, cria a marca `v1.3.0` e publica a página da versão com os arquivos. Se um desses testes falha, nada é publicado. O macOS é testado à parte e não segura a publicação. Se o número não mudou, ele só testa. Os pacotes não ficam no repositório: para gerar no seu computador, `uv run package.py`, na pasta `dist/`.
