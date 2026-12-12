@echo off
setlocal
cd /d "%~dp0"

echo [1/3] Instalando dependencias...
python -m pip install --upgrade pip
if errorlevel 1 goto erro
python -m pip install -r requirements.txt
if errorlevel 1 goto erro

echo.
echo [2/3] Gerando XTROG.exe...
pyinstaller --noconfirm --clean --onefile --windowed --name XTROG src\xtrog\main.py
if errorlevel 1 goto erro

echo.
echo [3/3] Concluido!
echo Executavel criado em: %CD%\dist\XTROG.exe
pause
exit /b 0

:erro
echo.
echo Ocorreu um erro durante a compilacao.
pause
exit /b 1
