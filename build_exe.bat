@echo off
setlocal
cd /d "%~dp0"

where pyinstaller >nul 2>nul
if %errorlevel% neq 0 (
    echo [1/3] PyInstaller 설치 중...
    python -m pip install pyinstaller
    if %errorlevel% neq 0 (
        echo PyInstaller 설치 실패. Python/pip 환경을 확인해주세요.
        pause
        exit /b 1
    )
)

echo [2/3] 실행파일 빌드 중...
pyinstaller --noconfirm --onefile --windowed --name stock_scalper_calculator stock_scalper_calculator.py
if %errorlevel% neq 0 (
    echo 빌드 실패.
    pause
    exit /b 1
)

echo [3/3] 완료!
echo dist\stock_scalper_calculator.exe 파일이 생성되었습니다.
pause
endlocal
