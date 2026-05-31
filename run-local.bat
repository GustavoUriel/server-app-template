@echo off
setlocal EnableExtensions
cd /d "%~dp0"

REM Desarrollo en Windows: MySQL Server local (sin Docker).
REM Solo override DB_HOST; user/password/database vienen del .env (mismos nombres que en el servidor).
set DB_HOST=127.0.0.1

echo ========================================
echo  Local dev - Windows + MySQL Server
echo ========================================
echo  DB_HOST=%DB_HOST%  (other DB_* from .env)
echo  App: http://localhost:8000
echo  OAuth callback: http://localhost:8000/auth/callback
echo ========================================
echo.

if exist ".venv\Scripts\activate.bat" (
    call ".venv\Scripts\activate.bat"
) else (
    echo Warning: .venv not found. Run setup-venv.bat first.
)

python app.py

endlocal
