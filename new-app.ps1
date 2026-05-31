#Requires -Version 5.1
<#
.SYNOPSIS
  Crea una nueva app Flask a partir de este template.

.EXAMPLE
  .\new-app.ps1 -Destination C:\code\mi-nueva-app -AppName "Mi Nueva App" -DbName mi_nueva_app
#>
param(
    [Parameter(Mandatory = $true)]
    [string]$Destination,

    [Parameter(Mandatory = $true)]
    [string]$AppName,

    [Parameter(Mandatory = $true)]
    [string]$DbName,

    [string]$DbUser = "",
    [int]$Port = 8000
)

$ErrorActionPreference = "Stop"
$Source = $PSScriptRoot

if (-not $DbUser) {
    $DbUser = "${DbName}_user"
}

$ComposeName = ($DbName -replace '_', '-')
$ContainerWeb = "${DbName}_web"
$ContainerDb = "${DbName}_db"
$LoggerName = $DbName

Write-Host "Copiando template a $Destination ..."
New-Item -ItemType Directory -Force -Path $Destination | Out-Null

$Exclude = @('.venv', '.git', '__pycache__', '.env')
Get-ChildItem -Path $Source -Force | Where-Object {
    $Exclude -notcontains $_.Name
} | Copy-Item -Destination $Destination -Recurse -Force

Write-Host "Reemplazando identificadores ..."
$Files = Get-ChildItem -Path $Destination -Recurse -File |
    Where-Object { $_.FullName -notmatch '\\\.venv\\' }

$Replacements = [ordered]@{
    'my_flask_app' = $DbName
    'my-flask-app' = $ComposeName
    'my_flask_app_web' = $ContainerWeb
    'my_flask_app_db' = $ContainerDb
    'my_flask_app_instance' = "${DbName}_instance"
    'My Flask App' = $AppName
}

foreach ($File in $Files) {
    $Content = Get-Content -Path $File.FullName -Raw -Encoding UTF8
    $Original = $Content
    foreach ($Key in $Replacements.Keys) {
        $Content = $Content.Replace($Key, $Replacements[$Key])
    }
    if ($Content -ne $Original) {
        Set-Content -Path $File.FullName -Value $Content -Encoding UTF8 -NoNewline
    }
}

# Actualizar logger en extensions.py (usa DbName sin guiones bajos a veces)
$ExtPath = Join-Path $Destination 'extensions.py'
if (Test-Path $ExtPath) {
    (Get-Content $ExtPath -Raw) -replace 'logging.getLogger\("[^"]+"\)', "logging.getLogger(`"$LoggerName`")" |
        Set-Content $ExtPath -Encoding UTF8 -NoNewline
}

Copy-Item (Join-Path $Source '.env.example') (Join-Path $Destination '.env') -Force

Write-Host ""
Write-Host "Listo: $Destination"
Write-Host "  APP_NAME=$AppName"
Write-Host "  DB_NAME=$DbName"
Write-Host "  DB_USER=$DbUser"
Write-Host "  docker compose name=$ComposeName"
Write-Host ""
Write-Host "Próximos pasos (Windows):"
Write-Host "  cd $Destination"
Write-Host "  .\setup-venv.bat"
Write-Host "  Crear DB en MySQL Server: initdb\local-windows-setup.sql.example"
Write-Host "  Editar .env (SECRET_KEY, OAuth, DB_PASSWORD, DEFAULT_ADMIN_EMAIL)"
Write-Host "  .\run-local.bat"
Write-Host "  git init && git add . && git commit -m 'Initial commit from template'"
