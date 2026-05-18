# 단타용 주가 계산기

구매 금액을 입력하면 **+5% ~ -5%** 범위의 목표 금액을 한 번에 보여주는 간단한 윈도우 계산기입니다.

## 1) 바로 실행 (Python 필요)

1. Python 3 설치
2. 이 폴더에서 `run_calculator.bat` 더블 클릭

또는 CMD에서 아래 명령 실행:

```bat
python stock_scalper_calculator.py
```

## 2) 실행파일(.exe) 만들기

아래 파일을 더블클릭하면 exe를 자동으로 빌드합니다.

- `build_exe.bat`

빌드가 끝나면 아래 경로에 생성됩니다.

- `dist\stock_scalper_calculator.exe`

> 참고: exe 빌드는 `PyInstaller`를 사용하며, 최초 1회 인터넷 연결이 필요할 수 있습니다.

## 기능

- 구매 금액 입력
- +5%부터 -5%까지 1% 단위 목표 금액 계산
- 표 형태로 결과 출력
