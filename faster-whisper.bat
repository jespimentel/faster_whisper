@echo off
title Transcricao de audio
cd /d "%~dp0"

where uv >nul 2>nul
if errorlevel 1 (
    echo O programa "uv" nao foi encontrado no PATH.
    echo.
    pause
    exit /b 1
)

uv run main.py
if errorlevel 1 (
    echo.
    echo O programa terminou com erro. Veja as mensagens acima.
)

echo.
pause
