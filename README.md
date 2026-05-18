# 단타용 주가 계산기

구매 금액을 입력하면 **+5% ~ -5%** 범위의 목표 금액을 한 번에 보여주는 간단한 윈도우 계산기입니다.

## 1) Python으로 바로 실행

1. Python 3 설치
2. 이 폴더에서 `run_calculator.bat` 더블 클릭

또는 CMD에서:

```bat
python stock_scalper_calculator.py
```

## 2) EXE 파일 만들기

`build_exe.bat`을 더블클릭하면 EXE를 자동으로 빌드합니다.

빌드 완료 후 생성 파일:

- `dist\stock_scalper_calculator.exe`

## 배치 파일 오류가 났던 경우

이전 배치 파일에서 한글/인코딩 영향으로 CMD 파싱 오류가 날 수 있어,
현재 버전은 CMD 호환을 위해 영문 메시지 기반으로 단순화했습니다.

## 기능

- 구매 금액 입력
- +5%부터 -5%까지 1% 단위 목표 금액 계산
- 표 형태로 결과 출력
