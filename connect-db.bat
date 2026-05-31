@echo off
setlocal EnableExtensions
cd /d "%~dp0"

REM Conecta a MySQL Server en Windows (127.0.0.1). Lee credenciales del .env.
set DB_HOST=127.0.0.1

if not exist ".env" (
    echo Error: .env not found. Copy .env.example to .env and edit it.
    exit /b 1
)

for /f "usebackq eol=# tokens=1,* delims==" %%A in (".env") do (
    if /i "%%A"=="DB_USER" set "DB_USER=%%B"
    if /i "%%A"=="DB_PASSWORD" set "DB_PASSWORD=%%B"
    if /i "%%A"=="DB_NAME" set "DB_NAME=%%B"
    if /i "%%A"=="DB_PORT" set "DB_PORT=%%B"
)

if not defined DB_PORT set DB_PORT=3306

echo ========================================
echo  MySQL Server local (Windows)
echo ========================================
echo  Host: %DB_HOST%:%DB_PORT%
echo  Database: %DB_NAME%
echo  User: %DB_USER%
echo ========================================
echo.

where mysql >nul 2>&1
if errorlevel 1 (
    echo mysql client not found in PATH.
    echo Add MySQL Server bin folder to PATH, or use MySQL Workbench.
    exit /b 1
)

mysql -h %DB_HOST% -P %DB_PORT% -u %DB_USER% -p%DB_PASSWORD% %DB_NAME%

endlocal
