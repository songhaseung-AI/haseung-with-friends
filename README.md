# haseung-with-friends

각 팀원이 독립적으로 오픈소스 SW를 만들고, 멤버별 폴더에 업로드했습니다.

## 팀원과 프로젝트
| 팀원 | GitHub | 폴더 | 프로젝트 |
|---|---|---|---|
| 송하승 (조장) | songhaseung-AI | songhaseung/ | Hugging Face 기반 한/영 문장 감정 분석기 |
| 성은 | joseph64v | seongeun/ | OpenCV 기반 얼굴 자동 모자이크 도구 |
| 찬민 | cksals06 | chanmin/ | 텍스트 길이·단어 수·미리보기 분석 모듈 |

## 송하승: 문장 감정 분석기
- 개요: Transformers 사전학습 모델로 문장의 감정을 1~5점 별점과 긍정/중립/부정으로 분석
- 사용 패키지: transformers, torch (정확한 버전은 songhaseung/README.md 참고)
- 실행: cd songhaseung 후 pip3 install -r requirements.txt, python3 main.py
- 참고 자료: https://huggingface.co/docs/transformers

## 성은: 얼굴 자동 모자이크 도구
- 개요: OpenCV Haar Cascade로 사진·웹캠 속 얼굴을 찾아 자동으로 모자이크/블러 처리 (custom 패키지 `seongeun/faceblur`)
- 사용 패키지 및 버전: Python 3.9 이상, opencv-python 4.x (4.8 이상 5.0 미만, 자세한 내용은 seongeun/README.md 참고)
- 실행 방법: cd seongeun 후 pip3 install -r requirements.txt, python3 main.py 사진.jpg (웹캠: python3 main.py --webcam)
- 참고 자료: https://docs.opencv.org/4.x/db/d28/tutorial_cascade_classifier.html

## 찬민: 텍스트 길이·단어 수·미리보기 분석기
- 개요: 입력 문장의 글자 수, 단어 수, 미리보기를 계산해 출력하는 파이썬 모듈 (`chanmin/app.py`)
- 사용 패키지 및 버전: Python 3.9 이상 (표준 라이브러리만 사용, 외부 패키지 없음)
- 실행 방법: `python3 chanmin/app.py`
- 참고 자료: Python 공식 문서 (https://docs.python.org/3/)
