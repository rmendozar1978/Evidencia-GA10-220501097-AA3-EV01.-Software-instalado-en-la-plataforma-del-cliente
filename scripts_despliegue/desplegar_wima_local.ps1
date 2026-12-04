<#
.SYNOPSIS
    Despliega localmente la plantilla HTML5 Switch sobre IIS Express (Plataforma WIMA).
.DESCRIPTION
    Valida la existencia de IIS Express y de los archivos de app_wima_landing,
    y levanta el sitio web local en el puerto indicado (por defecto 8080).
#>
param(
    [int]$Puerto = 8080,
    [switch]$AbrirNavegador
)

$ErrorActionPreference = "Stop"

$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$BaseDir = Split-Path -Parent $ScriptDir
$AppDir = Join-Path $BaseDir "app_wima_landing"
$IisExpress = "C:\Program Files\IIS Express\iisexpress.exe"

if (-not (Test-Path $IisExpress)) {
    Write-Error "No se encontró IIS Express en '$IisExpress'. Instálelo o habilite IIS desde Características de Windows."
}

if (-not (Test-Path (Join-Path $AppDir "index.html"))) {
    Write-Error "No se encontró index.html en '$AppDir'."
}

if (-not (Test-Path (Join-Path $AppDir "web.config"))) {
    Write-Error "No se encontró web.config en '$AppDir'."
}

$Url = "http://localhost:$Puerto/"
Write-Host "============================================================" -ForegroundColor Cyan
Write-Host " Despliegue Local WIMA - Evidencia GA10-220501097-AA3-EV01" -ForegroundColor Cyan
Write-Host "============================================================" -ForegroundColor Cyan
Write-Host "Directorio físico : $AppDir"
Write-Host "Servidor web      : IIS Express ($IisExpress)"
Write-Host "URL local         : $Url"
Write-Host "Presione Ctrl+C en la ventana de IIS Express para detener." -ForegroundColor Yellow

if ($AbrirNavegador) {
    Start-Process $Url
}

& $IisExpress /path:"$AppDir" /port:$Puerto /systray:false
