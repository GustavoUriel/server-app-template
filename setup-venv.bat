@echo off
setlocal EnableExtensions
cd /d "%~dp0"

echo ========================================
echo  Setup virtual environment
echo ========================================
echo.

set "PY_CMD="
where python >nul 2>&1
if not errorlevel 1 (
    python -c "import sys" >nul 2>&1
    if not errorlevel 1 set "PY_CMD=python"
)
if not defined PY_CMD (
    where py >nul 2>&1
    if not errorlevel 1 set "PY_CMD=py"
)
if not defined PY_CMD (
    echo Error: Python not found. Install Python or add it to PATH.
    exit /b 1
)

echo Using: %PY_CMD%

if exist ".venv" (
    echo .venv already exists.
) else (
    echo Creating .venv ...
    %PY_CMD% -m venv .venv
    if errorlevel 1 (
        echo Failed to create .venv
        exit /b 1
    )
    echo .venv created.
)

call ".venv\Scripts\activate.bat"
python -m pip install --upgrade pip
pip install -r requirements.txt

if not exist ".env" (
    echo.
    echo Copying .env.example to .env ...
    copy /Y ".env.example" ".env"
    echo Edit .env with your DB credentials and OAuth keys.
)

echo.
echo Done. Activate with: .venv\Scripts\activate.bat
echo Run locally with: run-local.bat

endlocal
