@echo off
setlocal
cd /d "%~dp0"
title XTROG - Instalador e compilador

set "TOOLS_DIR=%~dp0.xtrog-tools"
set "PYTHON_DIR=%~dp0.xtrog-python"
set "UV_EXE=%TOOLS_DIR%\uv.exe"
set "UV_ZIP=%TEMP%\xtrog-uv-%RANDOM%.zip"

echo ========================================
echo             XTROG BUILDER
echo ========================================
echo.

if not exist "%TOOLS_DIR%" mkdir "%TOOLS_DIR%"

if not exist "%UV_EXE%" (
    echo [1/4] Baixando o gerenciador portatil do XTROG...
    powershell -NoProfile -ExecutionPolicy Bypass -Command "$ErrorActionPreference='Stop'; Invoke-WebRequest -Uri 'https://github.com/astral-sh/uv/releases/latest/download/uv-x86_64-pc-windows-msvc.zip' -OutFile '%UV_ZIP%'; Expand-Archive -LiteralPath '%UV_ZIP%' -DestinationPath '%TOOLS_DIR%' -Force; Remove-Item -LiteralPath '%UV_ZIP%' -Force"
    if errorlevel 1 (
        echo ERRO: Nao foi possivel baixar as ferramentas. Verifique sua internet.
        goto erro
    )
)

if not exist "%UV_EXE%" (
    echo ERRO: O gerenciador portatil nao foi encontrado.
    goto erro
)

echo.
echo [2/4] Preparando o Python 3.12 portatil...
set "UV_PYTHON_INSTALL_DIR=%PYTHON_DIR%"
"%UV_EXE%" python install 3.12
if errorlevel 1 goto erro

echo.
echo [3/4] Instalando dependencias e compilando o XTROG...
"%UV_EXE%" run --python 3.12 --with-requirements requirements.txt -- python -m PyInstaller --noconfirm --clean --onefile --windowed --name XTROG --distpath . --workpath build\pyinstaller --specpath build src\xtrog\main.py
if errorlevel 1 goto erro

if not exist "%~dp0XTROG.exe" (
    echo ERRO: O executavel nao foi encontrado apos a compilacao.
    goto erro
)

echo.
echo [4/4] Executavel criado! Abrindo XTROG...
start "" "%~dp0XTROG.exe"

echo.
echo SUCESSO! O XTROG.exe esta na pasta principal.
echo O Python portatil foi guardado na pasta .xtrog-python.
echo Voce pode abrir XTROG.exe diretamente nas proximas vezes.
pause
exit /b 0

:erro
echo.
echo A compilacao nao foi concluida. Verifique a mensagem acima e sua conexao com a internet.
pause
exit /b 1
