# Instala uv, Python e o conjunto de skills de jogo em um projeto. Windows.
#   Dentro da pasta do jogo, sem baixar nada antes:
#     irm https://raw.githubusercontent.com/SawCunha/skills-jogo/main/install.ps1 | iex
#   Com opcoes:   & ([scriptblock]::Create((irm URL_ACIMA))) --engine unity
#   Do clone:     powershell -ExecutionPolicy Bypass -File install.ps1 PASTA_DO_JOGO [opcoes]
# A variavel SKILLS_JOGO_VERSAO escolhe outra versao, como v1.2.0, ou um ramo, como main (padrao: a ultima publicada).

function Instalar-SkillsJogo([string]$Aqui, [object[]]$Opcoes) {
    $ErrorActionPreference = 'Stop'
    $ProgressPreference = 'SilentlyContinue'   # a barra de progresso deixa o download lento no PowerShell 5
    $tmp = $null
    try {
        if (-not $Aqui -or -not (Test-Path (Join-Path $Aqui 'install.py'))) {
            [Net.ServicePointManager]::SecurityProtocol = [Net.ServicePointManager]::SecurityProtocol -bor [Net.SecurityProtocolType]::Tls12
            $repo = 'https://github.com/SawCunha/skills-jogo'
            $url = if ($env:SKILLS_JOGO_PACOTE) { $env:SKILLS_JOGO_PACOTE }
                   elseif ($env:SKILLS_JOGO_VERSAO) { "$repo/archive/$env:SKILLS_JOGO_VERSAO.zip" }
                   else { "$repo/releases/latest/download/skills-jogo.zip" }
            Write-Host "Baixando o conjunto ($(if ($env:SKILLS_JOGO_VERSAO) { $env:SKILLS_JOGO_VERSAO } else { 'ultima versao' }))"
            $tmp = Join-Path ([IO.Path]::GetTempPath()) ('sj-' + [guid]::NewGuid().ToString('N').Substring(0, 8))
            New-Item -ItemType Directory $tmp | Out-Null
            $zip = Join-Path $tmp 'c.zip'
            Invoke-WebRequest $url -OutFile $zip -UseBasicParsing
            Expand-Archive $zip (Join-Path $tmp 'c')
            $Aqui = (Get-ChildItem (Join-Path $tmp 'c') -Directory | Select-Object -First 1).FullName
        }

        if (-not (Get-Command uv -ErrorAction SilentlyContinue)) {
            $env:Path = (Join-Path $HOME '.local/bin') + [IO.Path]::PathSeparator + $env:Path
        }
        if (-not (Get-Command uv -ErrorAction SilentlyContinue)) {
            Write-Host 'Instalando o uv (instalador oficial: https://astral.sh/uv/install.ps1)'
            Invoke-RestMethod https://astral.sh/uv/install.ps1 | Invoke-Expression
            if (-not (Get-Command uv -ErrorAction SilentlyContinue)) {
                throw 'o uv nao apareceu. Abra um terminal novo e rode de novo.'
            }
        }

        # Erros de programa externo sao vistos por $LASTEXITCODE
        $ErrorActionPreference = 'Continue'
        uv python find 3.13 *> $null
        if ($LASTEXITCODE -ne 0) {
            Write-Host 'Instalando o Python 3.13 pelo uv'
            uv python install 3.13 | Out-Host
            if ($LASTEXITCODE -ne 0) { $global:LASTEXITCODE = 1; return }
        }
        $env:PYTHONUTF8 = '1'
        uv run --no-project --python 3.13 (Join-Path $Aqui 'install.py') @Opcoes
    }
    catch {
        Write-Host "Erro: $_"
        $global:LASTEXITCODE = 1
    }
    finally {
        if ($tmp) { Remove-Item -LiteralPath $tmp -Recurse -Force -ErrorAction SilentlyContinue }
    }
}

Instalar-SkillsJogo $PSScriptRoot $args
# 'exit' so quando e um arquivo: pelo iex ele fecharia a janela da pessoa
if ($PSCommandPath) { exit $LASTEXITCODE }
