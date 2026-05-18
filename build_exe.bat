@echo off
setlocal
cd /d "%~dp0"

where pyinstaller >nul 2>nul
if errorlevel 1 (
  echo [1/3] Installing PyInstaller...
  python -m pip install pyinstaller
  if errorlevel 1 (
    echo Failed to install PyInstaller.
    echo Check Python and pip, then try again.
    pause
    exit /b 1
  )
)

echo [2/3] Building EXE...
pyinstaller --noconfirm --onefile --windowed --name stock_scalper_calculator stock_scalper_calculator.py
if errorlevel 1 (
  echo Build failed.
  pause
  exit /b 1
)

echo [3/3] Done.
echo Output: dist\stock_scalper_calculator.exe
pause
endlocal
