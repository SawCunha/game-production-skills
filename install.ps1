# Instala uv, Python e o conjunto de skills de jogo em um projeto. Windows.
#   Dentro da pasta do jogo, sem baixar nada antes:
#     irm https://github.com/SawCunha/game-production-skills/releases/latest/download/install.ps1 | iex
#   Repositorio privado, com o GitHub CLI e login feito:
#     gh release download --repo SawCunha/game-production-skills --pattern install.ps1 --output - | Out-String | iex
#   Com opcoes:   & ([scriptblock]::Create((irm URL_ACIMA))) --engine unity
#   Com o arquivo ja baixado:   powershell -ExecutionPolicy Bypass -File install.ps1 PASTA_DO_JOGO [opcoes]
# Instala sempre a ultima versao publicada, mesmo rodando de um clone.
# A variavel SKILLS_JOGO_VERSAO escolhe outra publicada, como v1.2.0. Com 'local', usa os arquivos ao lado deste.

function Instalar-SkillsJogo([string]$Aqui, [object[]]$Opcoes) {
    $ErrorActionPreference = 'Stop'
    $ProgressPreference = 'SilentlyContinue'   # a barra de progresso deixa o download lento no PowerShell 5
    $tmp = $null
    try {
        $versao = "$env:SKILLS_JOGO_VERSAO"
        if ($versao -eq 'local') {
            if (-not $Aqui -or -not (Test-Path (Join-Path $Aqui 'install.py'))) { throw 'SKILLS_JOGO_VERSAO=local precisa do install.py ao lado deste arquivo.' }
            Write-Host "Usando os arquivos de $Aqui, nao a versao publicada"
        }
        else {
            if ($versao -and $versao -notmatch '^v\d+\.\d+\.\d+$') { throw 'SKILLS_JOGO_VERSAO precisa ser uma versao publicada, como v1.2.0.' }
            [Net.ServicePointManager]::SecurityProtocol = [Net.ServicePointManager]::SecurityProtocol -bor [Net.SecurityProtocolType]::Tls12
            $repo = 'SawCunha/game-production-skills'
            $url = if ($env:SKILLS_JOGO_PACOTE) { $env:SKILLS_JOGO_PACOTE }
                   elseif ($versao) { "https://github.com/$repo/releases/download/$versao/skills-jogo.zip" }
                   else { "https://github.com/$repo/releases/latest/download/skills-jogo.zip" }
            Write-Host "Baixando o conjunto ($(if ($versao) { $versao } else { 'ultima versao publicada' }))"
            $tmp = Join-Path ([IO.Path]::GetTempPath()) ('sj-' + [guid]::NewGuid().ToString('N').Substring(0, 8))
            New-Item -ItemType Directory $tmp | Out-Null
            $zip = Join-Path $tmp 'c.zip'
            try { Invoke-WebRequest $url -OutFile $zip -UseBasicParsing }
            catch {
                # Sem acesso aberto (repositorio privado), usa o login do GitHub CLI
                $baixou = $false
                if (-not $env:SKILLS_JOGO_PACOTE -and (Get-Command gh -ErrorAction SilentlyContinue)) {
                    $ErrorActionPreference = 'Continue'
                    $qual = @(if ($versao) { $versao })
                    gh release download @qual --repo $repo --pattern skills-jogo.zip --output $zip --clobber | Out-Host
                    $baixou = $LASTEXITCODE -eq 0
                    $ErrorActionPreference = 'Stop'
                }
                if (-not $baixou) { throw "nao consegui baixar $url. Confira a internet e se a versao foi publicada. Se o repositorio for privado, instale o GitHub CLI (https://cli.github.com), rode 'gh auth login' e tente de novo." }
            }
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
