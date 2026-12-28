# Instala uv, Python e o conjunto de skills de jogo em um projeto. Windows.
#   powershell -ExecutionPolicy Bypass -File instalar.ps1 PASTA_DO_JOGO [opcoes]
$ErrorActionPreference = 'Stop'
$aqui = Split-Path -Parent $MyInvocation.MyCommand.Path

if (-not (Get-Command uv -ErrorAction SilentlyContinue)) {
    $env:Path = (Join-Path $HOME '.local/bin') + [IO.Path]::PathSeparator + $env:Path
}
if (-not (Get-Command uv -ErrorAction SilentlyContinue)) {
    Write-Host 'Instalando o uv (instalador oficial: https://astral.sh/uv/install.ps1)'
    Invoke-RestMethod https://astral.sh/uv/install.ps1 | Invoke-Expression
    if (-not (Get-Command uv -ErrorAction SilentlyContinue)) {
        Write-Host 'Erro: o uv nao apareceu. Abra um terminal novo e rode de novo.'
        exit 1
    }
}
Write-Host "uv: $(uv --version)"

# Erros de programa externo sao vistos por $LASTEXITCODE
$ErrorActionPreference = 'Continue'
uv python find 3.13 *> $null
if ($LASTEXITCODE -ne 0) {
    Write-Host 'Instalando o Python 3.13 pelo uv'
    uv python install 3.13
    if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
}
$env:PYTHONUTF8 = '1'
uv run --no-project --python 3.13 (Join-Path $aqui 'instalar.py') @args
exit $LASTEXITCODE
