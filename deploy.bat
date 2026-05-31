@echo off
setlocal EnableExtensions

cd /d "%~dp0"

echo ========================================
echo  My Flask App - deploy
echo ========================================
echo.

echo Git remotes:
git remote -v
echo.

set /p PULL="Pull latest changes from remote? [y/N]: "
if /i "%PULL%"=="y" goto do_pull
if /i "%PULL%"=="yes" goto do_pull
echo.
echo Skipping git pull.
echo.
goto ask_restart

:do_pull
echo.
echo Pulling...
git pull
if errorlevel 1 (
    echo git pull failed.
    exit /b 1
)
echo.

:ask_restart
set /p RESTART="Restart the server? [y/N]: "
if /i not "%RESTART%"=="y" if /i not "%RESTART%"=="yes" (
    echo.
    echo Skipping Docker restart.
    goto end
)

echo.
set /p REBUILD="Also rebuild the Docker image? [y/N]: "
if /i "%REBUILD%"=="y" goto do_rebuild
if /i "%REBUILD%"=="yes" goto do_rebuild

echo Restarting Docker (no rebuild)...
docker compose restart web
if errorlevel 1 (
    echo docker compose failed.
    exit /b 1
)
goto show_status

:do_rebuild
echo Rebuilding and restarting Docker...
docker compose up -d --build
if errorlevel 1 (
    echo docker compose failed.
    exit /b 1
)

:show_status
echo.
echo Done. Container status:
docker compose ps

:end
endlocal
