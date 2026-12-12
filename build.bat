@echo off
setlocal
cd /d "%~dp0"
title XTROG - Instalador e compilador

echo ========================================
echo             XTROG BUILDER
echo ========================================
echo.

where python >nul 2>nul
if errorlevel 1 (
    echo ERRO: Python nao foi encontrado.
    echo Instale o Python 3.12 ou superior e marque "Add Python to PATH".
    goto erro
)

echo [1/3] Instalando dependencias...
python -m pip install -r requirements.txt
if errorlevel 1 goto erro

echo.
echo [2/3] Gerando XTROG.exe na pasta principal...
python -m PyInstaller --noconfirm --clean --onefile --windowed --name XTROG --distpath . --workpath build\pyinstaller --specpath build src\xtrog\main.py
if errorlevel 1 goto erro

if not exist "%~dp0XTROG.exe" (
    echo ERRO: O executavel nao foi encontrado apos a compilacao.
    goto erro
)

echo.
echo [3/3] Executavel criado! Abrindo XTROG...
start "" "%~dp0XTROG.exe"

echo.
echo O XTROG.exe esta na mesma pasta deste arquivo.
echo Voce pode abrir o XTROG.exe diretamente nas proximas vezes.
pause
exit /b 0

:erro
echo.
echo A compilacao nao foi concluida. Leia a mensagem de erro acima.
pause
exit /b 1
