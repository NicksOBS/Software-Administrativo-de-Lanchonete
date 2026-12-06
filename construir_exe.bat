@echo off
REM Gera o programa em dist\Lanchonete\Lanchonete.exe (rode na pasta do projeto).
call .venv\Scripts\activate.bat
pip install pyinstaller
pyinstaller --noconfirm --clean --windowed --name Lanchonete --collect-all customtkinter main.py
echo.
echo Pronto: dist\Lanchonete\Lanchonete.exe
pause
