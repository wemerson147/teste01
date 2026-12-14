<#
.SYNOPSIS
  Executa um bloco de comando e devolve só um resumo curto da saída.

.DESCRIPTION
  Entrega o benefício que o Context Mode prometia (poupar contexto de saídas
  grandes) SEM reter nada: não grava em disco, não indexa, não envia para fora.
  A saída completa existe só na memória do processo e some ao terminar.

  Trava de confidencialidade: se a saída contiver "confidencial: true", o
  script NÃO imprime nenhuma linha dela. Mostra apenas contagens e um aviso.

.PARAMETER Bloco
  Bloco de script a executar, por exemplo { .\validar-orquestrador.ps1 }.

.PARAMETER Linhas
  Máximo de linhas de erro/aviso mostradas (padrão 20).

.PARAMETER Cauda
  Quantas linhas finais mostrar (padrão 5).

.EXAMPLE
  .\resumir-saida.ps1 -Bloco { git log --oneline } -Linhas 10
#>
param(
    [Parameter(Mandatory = $true)][scriptblock]$Bloco,
    [int]$Linhas = 20,
    [int]$Cauda = 5
)

$padraoProblema = 'error|erro|fail|falha|exception|exce[cç][aã]o|warning|aviso'
$padraoConfidencial = 'confidencial\s*:\s*true'
$maxLargura = 200

$global:LASTEXITCODE = $null
$saida = @(& $Bloco 2>&1 | ForEach-Object { "$_" })
$codigo = $global:LASTEXITCODE

$total = $saida.Count
$problemas = @($saida | Where-Object { $_ -match $padraoProblema })
$temConfidencial = [bool]($saida | Where-Object { $_ -match $padraoConfidencial } | Select-Object -First 1)

Write-Output "== Resumo =="
Write-Output ("Linhas de saída: {0}" -f $total)
Write-Output ("Linhas com erro/aviso: {0}" -f $problemas.Count)
if ($null -ne $codigo) {
    Write-Output ("Código de saída: {0}" -f $codigo)
} else {
    Write-Output "Código de saída: n/d (comando não nativo)"
}

if ($temConfidencial) {
    Write-Output ""
    Write-Output "AVISO: a saída contém marca de conteúdo confidencial."
    Write-Output "Nenhuma linha foi exibida. Consulte a fonte diretamente, sob sua responsabilidade."
    return
}

if ($problemas.Count -gt 0) {
    Write-Output ""
    Write-Output ("== Primeiras {0} linhas com erro/aviso ==" -f [Math]::Min($Linhas, $problemas.Count))
    $problemas | Select-Object -First $Linhas | ForEach-Object {
        if ($_.Length -gt $maxLargura) { $_.Substring(0, $maxLargura) + '...' } else { $_ }
    }
}

if ($total -gt 0 -and $Cauda -gt 0) {
    Write-Output ""
    Write-Output ("== Últimas {0} linhas ==" -f [Math]::Min($Cauda, $total))
    $saida | Select-Object -Last $Cauda | ForEach-Object {
        if ($_.Length -gt $maxLargura) { $_.Substring(0, $maxLargura) + '...' } else { $_ }
    }
}
