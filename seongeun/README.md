# seongeun : 얼굴 자동 모자이크 도구 (Face Mosaic)

사진이나 웹캠 화면에서 사람 얼굴을 자동으로 찾아 모자이크 또는 블러 처리하는 파이썬 프로그램입니다.
SNS에 사진을 올리기 전에 다른 사람의 얼굴을 일일이 가리는 번거로움을 줄이기 위해 만들었습니다.

## 프로젝트 개요
- OpenCV의 Haar Cascade 얼굴 검출기(`haarcascade_frontalface_default.xml`)로 얼굴 위치를 찾습니다.
- 찾은 얼굴 영역을 조금 넓힌 뒤 **모자이크**(작게 줄였다가 다시 키우기) 또는 **블러**(GaussianBlur)로 가립니다.
- 큰 스마트폰 사진은 줄여서 검출한 뒤 좌표를 원래 크기로 되돌리므로 빠르게 처리됩니다.
- 사진 한 장 처리 모드와 웹캠 실시간 모드를 지원합니다.
- 얼굴 검출과 가리기 기능은 직접 만든 패키지 `faceblur`로 분리했습니다.

## 데모
웹캠 실시간 모드로 찍은 결과입니다. 검출된 얼굴이 자동으로 모자이크 처리됩니다.

![demo](images/demo.jpg)

## 사용한 패키지와 버전
| 패키지 | 버전 | 비고 |
|---|---|---|
| Python | 3.9 이상 | |
| opencv-python | 4.8 이상, 5.0 미만 (4.14.0에서 테스트) | 얼굴 검출, 이미지 처리, 웹캠 |
| numpy | opencv-python 설치 시 함께 설치됨 | |

> OpenCV 5.x 패키지에는 얼굴 검출용 Haar Cascade 파일이 들어 있지 않아서 4.x 버전을 사용합니다.

## 설치
```bash
cd seongeun
pip3 install -r requirements.txt
```

## 실행 방법
사진 한 장 처리 (결과는 `result.jpg`로 저장)
```bash
python3 main.py 사진.jpg
```

옵션 예시
```bash
python3 main.py 사진.jpg -o out.jpg       # 저장 파일 이름 지정
python3 main.py 사진.jpg -m blur          # 모자이크 대신 블러
python3 main.py 사진.jpg -s 20            # 더 강하게 가리기
python3 main.py 사진.jpg --box            # 찾은 얼굴에 초록색 박스 표시
```

웹캠 실시간 모드 (`s`: 현재 화면 저장, `q`: 종료)
```bash
python3 main.py --webcam
```

| 옵션 | 설명 | 기본값 |
|---|---|---|
| `-o`, `--output` | 저장할 파일 이름 | `result.jpg` |
| `-m`, `--mode` | `mosaic` 또는 `blur` | `mosaic` |
| `-s`, `--strength` | 가리는 강도 (클수록 강함) | `12` |
| `--box` | 찾은 얼굴에 박스 표시 | 끔 |
| `--webcam` | 웹캠 실시간 모드 | 끔 |

## 파일 구성
```
seongeun/
├── main.py              # 실행 파일 (사진 모드, 웹캠 모드)
├── faceblur/            # 직접 만든 패키지
│   ├── __init__.py
│   ├── detector.py      # 얼굴 검출 (Haar Cascade)
│   └── effects.py       # 모자이크 / 블러 처리
├── images/demo.jpg      # 데모 이미지
└── requirements.txt
```

## 한계
- 정면 얼굴 위주로 학습된 모델이라 옆모습이나 많이 가려진 얼굴은 놓칠 수 있습니다. 결과 사진을 올리기 전에 꼭 확인하세요.

## 참고 자료
- OpenCV Cascade Classifier 튜토리얼: https://docs.opencv.org/4.x/db/d28/tutorial_cascade_classifier.html
- OpenCV Smoothing Images (GaussianBlur): https://docs.opencv.org/4.x/d4/d13/tutorial_py_filtering.html
- OpenCV 기본 제공 Haar Cascade 파일: https://github.com/opencv/opencv/tree/4.x/data/haarcascades
- 가천대학교 오픈소스SW 수업 자료 (OpenCV 실습)
