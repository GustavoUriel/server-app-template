# Desarrollo en Windows: MySQL Server local (sin Docker).
# Solo override DB_HOST; user/password/database vienen del .env.
$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot

$env:DB_HOST = "127.0.0.1"

Write-Host "========================================"
Write-Host " Local dev - Windows + MySQL Server"
Write-Host "========================================"
Write-Host " DB_HOST=$($env:DB_HOST)  (other DB_* from .env)"
Write-Host " App: http://localhost:8000"
Write-Host " OAuth: http://localhost:8000/auth/callback"
Write-Host "========================================"
Write-Host ""

if (Test-Path ".\.venv\Scripts\Activate.ps1") {
    . ".\.venv\Scripts\Activate.ps1"
} else {
    Write-Warning ".venv not found. Run setup-venv.bat first."
}

python app.py
