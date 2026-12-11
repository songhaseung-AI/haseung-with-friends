# haseung-with-friends : 문장 감정 분석기

## 프로젝트 개요
Hugging Face Transformers의 사전학습 모델을 이용해 한국어/영어 문장의 감정을
1~5점 별점과 긍정/중립/부정 라벨로 분석하는 오픈소스 프로그램입니다.

## 데모
(실행 화면 캡처는 images 폴더에 추가 예정)

## 사용한 패키지와 버전
- Python 3.x
- transformers (버전은 pip3 list 로 확인한 값으로 수정)
- torch (버전은 pip3 list 로 확인한 값으로 수정)
- 모델: nlptown/bert-base-multilingual-uncased-sentiment

## 실행 방법
1. 패키지 설치: pip3 install -r requirements.txt
2. 실행: python3 main.py

## 파일 구성
- main.py : 실행 파일
- analyzer.py : 감정 분석 모듈 (custom)
- utils.py : 별점 변환 모듈 (custom)

## 참고 자료
- https://huggingface.co/docs/transformers
- https://huggingface.co/nlptown/bert-base-multilingual-uncased-sentiment

## 팀원
- songhaseung-AI (조장)
- 성은
- 찬민
