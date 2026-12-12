@echo off
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
pyinstaller --noconfirm --onefile --windowed --name XTROG main.py
echo.
echo Executavel criado em: dist\XTROG.exe
pause
