# songhaseung : 문장 감정 분석기

Hugging Face Transformers 모델로 한국어/영어 문장의 감정을 별점과 긍정/중립/부정으로 분석합니다.

## 실행 방법
    pip3 install -r requirements.txt
    python3 main.py

## 파일 구성
- main.py : 실행 파일
- analyzer.py : 감정 분석 모듈 (custom)
- utils.py : 별점 변환 모듈 (custom)
